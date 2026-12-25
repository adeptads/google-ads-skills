"""Build the release ZIPs in dist/ and CATALOG.md from skills/ and agents/."""
import argparse
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
DOWNLOADS = "https://github.com/adeptads/google-ads-skills/releases/latest/download"
SOURCE_TYPES = {".md", ".csv", ".py", ".json", ".txt", ".tsv"}
PACKS = {
    "create": (
        "Create a campaign",
        "Research an offer, group keywords, write Search ads and check a campaign before launch.",
        "campaign-builder campaign-brief offer-research keyword-research ad-group-structure "
        "landing-page-match ad-copy ad-assets claim-review localization campaign-naming launch-checklist",
    ),
    "expand": (
        "Expand an existing campaign",
        "Choose the next keywords, ad groups, locations or tests for a campaign that is already running.",
        "expansion-planner campaign-expansion search-terms keyword-overlap negative-keywords "
        "wasted-spend quality-score geo-performance experiment-plan",
    ),
    "performance": (
        "Audit and report",
        "Audit a Google Ads account, explain cost and conversion changes and write client reports.",
        "account-audit conversion-audit utm-builder anomaly-detection cpa-diagnostics "
        "bid-strategy day-hour device-performance budget-pacing budget-scenarios roas-forecast "
        "ab-test-analysis weekly-report client-report",
    ),
    "organic": (
        "SEO and AI visibility",
        "Find search fixes and page ideas, and check what AI answers say about a business.",
        "seo-audit search-console-opportunities programmatic-pages ai-visibility citation-gaps "
        "answer-optimization brand-monitoring competitor-review landing-page-audit",
    ),
    "creative": (
        "Creative and customer research",
        "Turn customer evidence into messages, video briefs, emails and creative tests.",
        "customer-research message-testing video-brief creator-shortlist creative-fatigue "
        "content-repurposing email-sequence",
    ),
    "channels": (
        "Compare channels",
        "Review Meta, Microsoft, TikTok and Reddit ads and decide where the next budget goes.",
        "meta-ads-audit audience-overlap retargeting-window microsoft-search tiktok-ads reddit-ads "
        "channel-mix attribution conversion-paths",
    ),
}
PICK_ONE = """AdeptAds marketing skills, one ZIP per skill
============================================

Unzip this file first. Each ZIP inside is one skill.
Want everything at once? Use all-skills.zip instead:
{downloads}/all-skills.zip

Which one to pick
-----------------
Building a new campaign     google-ads-campaign-builder.zip
Growing a running campaign  google-ads-search-terms.zip
Explaining last week        google-ads-weekly-report.zip
The full list is at the end of this file.

How to upload it to Claude
--------------------------
1. In Settings > Capabilities, turn on code execution and file creation.
2. Open Plugins in the sidebar, then Add > Upload plugin.
   If the sidebar says Customize, open Customize > Skills,
   select + and Create skill, then Upload a skill.
3. Choose one ZIP from this folder. Do not upload individual-skills.zip itself.

For Claude Code, unzip the skill into ~/.claude/skills/ and start a new session.

All skills
----------
"""


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def manifest():
    claude, shared = load(".claude-plugin/plugin.json"), load("plugin.json")
    for field in ("name", "version"):
        if claude[field] != shared[field]:
            raise ValueError(f"plugin.json and .claude-plugin/plugin.json disagree on {field}")
    return claude


def archive(files):
    stream = BytesIO()
    with ZipFile(stream, "w") as output:
        for filename, data in sorted(files.items()):
            info = ZipInfo(filename, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            output.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    return stream.getvalue()


def skill_files(folder):
    files = {}
    for path in sorted(folder.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink: {path}")
        if path.is_file() and path.suffix in SOURCE_TYPES:
            files[path.relative_to(folder.parent).as_posix()] = path.read_bytes()
    return files


def plugin(details, files):
    """Wrap skill files as an uploadable plugin with the specialists they name."""
    text = b"\n".join(files[name] for name in files if name.endswith(".md")).decode("utf-8")
    bundle = {
        ".claude-plugin/plugin.json": (json.dumps(details, indent=2) + "\n").encode(),
        "LICENSE": (ROOT / "LICENSE").read_bytes(),
    }
    bundle.update({"skills/" + name: data for name, data in files.items()})
    for agent in sorted((ROOT / "agents").glob("*.md")):
        if agent.stem in text:
            bundle["agents/" + agent.name] = agent.read_bytes()
    return archive(bundle)


def assemble():
    """Return the ZIP files by name, and the catalog text."""
    base = manifest()
    folders = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    used, combined, singles, products = set(), {}, {}, {}
    guide = [PICK_ONE.format(downloads=DOWNLOADS)]
    index = [
        "# Choose a marketing skill",
        "",
        "Open a workflow for the inputs, decision rules and a worked example. "
        "Each pack works independently and uploads to Claude as one plugin. "
        "[Installation](README.md#install) · "
        f"[All skills]({DOWNLOADS}/all-skills.zip) · "
        f"[Individual ZIP files]({DOWNLOADS}/individual-skills.zip)",
        "",
    ]
    for slug, (label, description, members) in PACKS.items():
        pack = {}
        guide.append(f"{label}\n")
        index += [
            f"## {label}",
            "",
            f"[Download this pack]({DOWNLOADS}/{slug}.zip)",
            "",
            "| Skill | Job |",
            "| --- | --- |",
        ]
        for key in members.split():
            names = folders.intersection({"google-ads-" + key, "marketing-" + key})
            if len(names) != 1 or names & used:
                raise ValueError(f"Missing or duplicate skill: {key}")
            name = names.pop()
            used.add(name)
            files = skill_files(ROOT / "skills" / name)
            title = next(
                line[2:]
                for line in files[name + "/SKILL.md"].decode("utf-8").splitlines()
                if line.startswith("# ")
            )
            index.append(f"| [{key}](skills/{name}/SKILL.md) | {title} |")
            guide.append(f"  {name}.zip\n    {title}\n")
            pack.update(files)
            singles[name + ".zip"] = archive(files)
        index.append("")
        guide.append("\n")
        products[slug + ".zip"] = plugin(
            {**base, "name": f"{base['name']}-{slug}", "description": description}, pack
        )
        combined.update(pack)
    if folders != used:
        raise ValueError(f"Unlisted skills: {folders - used}")
    singles["README.txt"] = "".join(guide).rstrip().encode() + b"\n"
    products["all-skills.zip"] = plugin(base, combined)
    products["individual-skills.zip"] = archive(singles)
    return products, "\n".join(index)


def release_notes(tag):
    version = manifest()["version"]
    if tag != "v" + version:
        raise ValueError(f"Tag {tag} does not match manifest version {version}")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    section = re.search(
        rf"^## {re.escape(version)}(?=\s)[^\n]*\n(.*?)(?=^## |\Z)", changelog, re.M | re.S
    )
    if not section or not section.group(1).strip():
        raise ValueError(f"CHANGELOG.md has no notes for {version}")
    return section.group(1).strip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="build in memory and compare CATALOG.md")
    group.add_argument("--release", metavar="TAG", help="check the tag and write release notes too")
    args = parser.parse_args()

    notes = release_notes(args.release) if args.release else None
    products, catalog = assemble()
    current = ROOT / "CATALOG.md"
    if args.check or args.release:
        if not current.exists() or current.read_text(encoding="utf-8") != catalog:
            raise ValueError("CATALOG.md is out of date. Run python3 scripts/package.py")
    else:
        current.write_text(catalog, encoding="utf-8")
    if not args.check:
        DIST.mkdir(exist_ok=True)
        for name, content in products.items():
            (DIST / name).write_bytes(content)
        if notes:
            (DIST / "release-notes.md").write_text(notes, encoding="utf-8")
    for name, content in products.items():
        print(name, len(content))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        raise SystemExit(str(error))
