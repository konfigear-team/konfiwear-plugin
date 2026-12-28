"""Check the public plugin offline and build a deterministic Claude upload."""
import hashlib
import json
import re
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def load(path):
    return json.loads(read(path))


manifest = load(".claude-plugin/plugin.json")
market = load(".claude-plugin/marketplace.json")
require(market["plugins"][0]["source"] == "./", "Marketplace root")
require(market["plugins"][0]["name"] == manifest["name"] == "konfiwear", "Plugin name")
require(market["name"] == "konfiwear-plugins", "Marketplace name")
require("## " + manifest["version"] in read("CHANGELOG.md"), "Missing release notes")
require(manifest.get("license") == "Apache-2.0", "Expected an Apache-2.0 manifest")
legal = {name: read(name) for name in ("LICENSE", "NOTICE", "TRADEMARKS.md")}
# Match the canonical text from https://www.apache.org/licenses/LICENSE-2.0.txt
require(hashlib.sha256(legal["LICENSE"].encode()).hexdigest() ==
        "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30",
        "Unexpected Apache license text")
require("KONFIGEAR SP, S.L." in legal["NOTICE"], "Missing copyright holder")
for asset in ("assets/konfiwear.svg", ".claude-plugin/icon.png"):
    require(asset in legal["TRADEMARKS.md"], f"Missing brand asset declaration for {asset}")
# Claude signs in on a Konfiwear page: no key may be asked for or stored here.
require("userConfig" not in manifest, "The plugin must not ask for a credential")
require(load(".mcp.json") == {"mcpServers": {"konfiwear": {
    "type": "http", "url": "https://konfiwear.com/api/mcp",
}}}, "Check the endpoint; it takes no headers")

# A copy of the list the Konfiwear server writes in its own tests.
scopes = {tool["name"]: tool["scopes"] for tool in load("tools.json")}
tools = set(scopes)
# Every snake_case word in a doc or skill has to be the name of a tool, or one
# of these values that a tool takes.
TOOL_VALUES = {"product_photo", "fabric_image", "opt_in"}
ANY_TOOL = re.compile(r"\b[a-z]+(?:_[a-z]+)+\b")

rows = re.findall(r"^\| `([a-z]+_[a-z_]+)` \| ([^|]+) \|", read("docs/tools.md"), re.M)
documented = {name: re.findall(r"`([a-z]+:[a-z-]+)`", cell) for name, cell in rows}
require(len(rows) == len(documented), "docs/tools.md lists a tool twice")
require(documented == scopes, "docs/tools.md differs from tools.json: "
        f"{sorted(k for k in documented.keys() | tools if documented.get(k) != scopes.get(k))}")

skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
require(len(skills) == sum(p.is_dir() for p in (ROOT / "skills").iterdir()),
        "A skill folder without SKILL.md")
covered = set()
for p in skills:
    contents = read(p)
    header = re.match(r"^---\nname: ([a-z-]+)\ndescription: ([^\n]+)\n---\n", contents)
    require(header and header[1] == p.parent.name and len(header[2]) <= 1024, p)
    mentioned = set(ANY_TOOL.findall(contents))
    require("get_workspace_setup" in mentioned, p)
    covered.update(mentioned)
    for example in re.findall(r"```json\n(.*?)\n```", contents, re.S):
        json.loads(example)
require(tools <= covered, f"In no skill: {sorted(tools - covered)}")

readme = read("README.md")
for p in skills:
    require(f"](skills/{p.parent.name}/SKILL.md)" in readme, f"Not in the README: {p.parent.name}")
counts = set(re.findall(r"\b(\d+) tools\b", readme))
require(counts == {str(len(tools))}, f"The README counts {counts} tools, not {len(tools)}")

for p in [*ROOT.glob("*.md"), *ROOT.glob("docs/*.md"), *ROOT.glob("examples/*.md"), *skills]:
    unknown = set(ANY_TOOL.findall(read(p))) - tools - TOOL_VALUES
    require(not unknown, f"{p}: no such tool: {sorted(unknown)}")
    for link in re.findall(r"\]\(([^)]+)\)", read(p)):
        if link.startswith("https://"):
            continue
        path, _, anchor = link.partition("#")
        target = (p.parent / path).resolve() if path else p
        require(target.is_relative_to(ROOT) and target.is_file(), f"{p}: {link}")
        if anchor:
            heads = re.findall(r"^#+ (.+)$", read(target), re.M)
            require(anchor in [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in heads], link)
require((ROOT / "assets/konfiwear.svg").is_file(), "Missing logo")

calls = load("examples/harbor.json")
require({c["name"] for c in calls} <= tools, "The sample calls an unknown tool")
require(calls[0]["name"] == calls[-1]["name"] == "get_workspace_setup", "Setup checks")
colors, palettes, paths, fonts, queries, patterns, products = set(), {}, set(), set(), set(), set(), set()
for call in calls:
    name, args = call["name"], call["arguments"]
    if name == "save_colors":
        for row in args["colors"]:
            require(row["name"] and re.fullmatch("#[0-9A-F]{6}", row["hex"]), row)
            colors.add(row["hex"])
    elif name == "save_palette":
        require(set(args["colors"]) <= colors, "Save colors first")
        palettes[args["name"]] = args["colors"]
    elif name == "save_categories":
        for row in args["categories"]:
            path = row["path"]
            require(1 <= len(path) <= 5, row)
            paths.update(tuple(path[:i]) for i in range(1, len(path) + 1))
    elif name == "save_products":
        for row in args["products"]:
            require(re.fullmatch(r"[a-z0-9_-]{1,100}", row["code"]), row)
            require(all(tuple(path) in paths for path in row["categories"]), "Save categories first")
            tiers = row["priceTiers"]
            require(all(a["max"] is not None and a["max"] < b["min"]
                        for a, b in zip(tiers, tiers[1:])), "Price steps overlap")
            require(row["enabled"] is False, "The sample products stay hidden")
            products.add(row["code"])
    elif name == "search_google_fonts":
        queries.add(args["query"])
    elif name == "save_fonts":
        for row in args["fonts"]:
            require(row["family"] in queries, "Search first")
            fonts.add(row["family"])
    elif name == "save_patterns":
        for row in args["patterns"]:
            require(ElementTree.fromstring(row["svg"]).get("viewBox"), "A tile needs a viewBox")
            require(row["enabled"] is False, "The sample pattern stays hidden")
            patterns.add(row["name"])
require(list(map(len, [colors, palettes, paths, products, fonts, patterns])) == [3, 2, 3, 2, 1, 1],
        "Sample counts")
require(palettes["Home"] == ["#102B46", "#17B6AE", "#F7F5EF"], "Home order")
require(palettes["Away"] == ["#F7F5EF", "#102B46"], "Away order")

files = {".claude-plugin/plugin.json": json.dumps(manifest, indent=2) + "\n"}
files.update(legal)
files.update({p.relative_to(ROOT).as_posix(): read(p) for p in skills})
out = ROOT / "dist/konfiwear-claude.zip"
out.parent.mkdir(exist_ok=True)
icon_path = ".claude-plugin/icon.png"
icon = (ROOT / icon_path).read_bytes()
# Approved Konfiwear shirt mark from the brand kit, independent of site favicons.
require(hashlib.sha256(icon).hexdigest() ==
        "3aeb59e47728fcafd32fabe4fb878ea760d23f2b441639f16f2a3cbc70e88284",
        "Check the Konfiwear icon against the approved brand artwork")
files[icon_path] = icon
with ZipFile(out, "w") as archive:
    for name, contents in files.items():
        entry = ZipInfo(name)
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, contents, compress_type=ZIP_DEFLATED)
with ZipFile(out) as archive:
    require(archive.read(icon_path) == icon, "Upload icon differs from the plugin icon")
    for name, content in legal.items():
        require(archive.read(name) == content.encode(), f"Incorrect {name} in release")
    require(json.loads(archive.read(".claude-plugin/plugin.json")) == manifest, "Upload manifest")
    require(archive.testzip() is None and set(archive.namelist()) == set(files), "Upload package")
print(f"Verified {len(skills)} skills, {len(tools)} tools, docs and sample. Built {out.name}.")
