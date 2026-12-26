"""Check the public plugin offline and build a deterministic Claude upload."""
import json
import re
from pathlib import Path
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
key = manifest["userConfig"]["workspace_key"]
require(key["required"] and key["sensitive"] and "default" not in key, "Protected credential")
require(load(".mcp.json") == {"mcpServers": {"konfiwear": {
    "type": "http", "url": "https://konfiwear.com/api/mcp",
    "headers": {"x-api-key": "${user_config.workspace_key}"},
}}}, "Check the endpoint and credential reference")

expected = {"onboarding", "workspace-setup", "color-management", "palette-management",
            "category-management", "font-management"}
skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
require({p.parent.name for p in skills} == expected, "Skill directory mismatch")
tools = set(re.findall(r"^\| `([a-z_]+)` \|", read("docs/tools.md"), re.M))
require(len(tools) == 11, "Expected eleven tools")
covered = set()
for p in skills:
    contents = read(p)
    header = re.match(r"^---\nname: ([a-z-]+)\ndescription: ([^\n]+)\n---\n", contents)
    require(header and header[1] == p.parent.name and len(header[2]) <= 1024, p)
    mentioned = set(re.findall(r"`((?:get|save|list|search|update)_[a-z_]+)`", contents))
    require("get_workspace_setup" in mentioned and mentioned <= tools, p)
    covered.update(mentioned)
    for example in re.findall(r"```json\n(.*?)\n```", contents, re.S):
        json.loads(example)
require(covered == tools, "Missing skill coverage")
for p in [*ROOT.glob("*.md"), *ROOT.glob("docs/*.md"), *ROOT.glob("examples/*.md"), *skills]:
    for link in re.findall(r"\]\(([^)]+)\)", read(p)):
        if link.startswith("https://"):
            continue
        path, _, anchor = link.partition("#")
        target = (p.parent / path).resolve() if path else p
        require(target.is_relative_to(ROOT) and target.is_file(), f"{p}: {link}")
        if anchor:
            heads = re.findall(r"^#+ (.+)$", read(target), re.M)
            require(anchor in [h.lower().replace(" ", "-") for h in heads], link)
require((ROOT / "assets/konfiwear.svg").is_file(), "Missing logo")

calls = load("examples/harbor.json")
require({c["name"] for c in calls} == tools - {"update_category"}, "Sample tool coverage")
require(calls[0]["name"] == calls[-1]["name"] == "get_workspace_setup", "Setup checks")
colors, palettes, paths, fonts, queries = set(), {}, set(), set(), set()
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
    elif name == "search_google_fonts":
        queries.add(args["query"])
    elif name == "save_fonts":
        for row in args["fonts"]:
            require(row["family"] in queries, "Search first")
            fonts.add(row["family"])
require(list(map(len, [colors, palettes, paths, fonts])) == [3, 2, 3, 1], "Sample counts")
require(palettes["Home"] == ["#102B46", "#17B6AE", "#F7F5EF"], "Home order")
require(palettes["Away"] == ["#F7F5EF", "#102B46"], "Away order")

manifest.pop("userConfig")
files = {".claude-plugin/plugin.json": json.dumps(manifest, indent=2) + "\n"}
files.update({p.relative_to(ROOT).as_posix(): read(p) for p in skills})
out = ROOT / "dist/konfiwear-claude.zip"
out.parent.mkdir(exist_ok=True)
files[".claude-plugin/icon.png"] = (ROOT / ".claude-plugin/icon.png").read_bytes()
with ZipFile(out, "w") as archive:
    for name, contents in files.items():
        entry = ZipInfo(name)
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, contents, compress_type=ZIP_DEFLATED)
with ZipFile(out) as archive:
    require(archive.testzip() is None and set(archive.namelist()) == set(files), "Upload package")
print(f"Verified {len(skills)} skills, {len(tools)} tools, docs and sample. Built {out.name}.")
