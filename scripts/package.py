"""Build reproducible category, full-library and single-skill downloads."""
from io import BytesIO
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
PACKS = {
    "create": (
        "Create a campaign",
        "campaign-builder campaign-brief offer-research keyword-research ad-group-structure "
        "landing-page-match ad-copy ad-assets claim-review localization campaign-naming launch-checklist",
    ),
    "expand": (
        "Expand an existing campaign",
        "expansion-planner campaign-expansion search-terms keyword-overlap negative-keywords "
        "wasted-spend quality-score geo-performance experiment-plan",
    ),
    "performance": (
        "Audit and report",
        "account-audit conversion-audit utm-builder anomaly-detection cpa-diagnostics "
        "bid-strategy day-hour device-performance budget-pacing budget-scenarios roas-forecast "
        "ab-test-analysis weekly-report client-report",
    ),
    "organic": (
        "SEO and AI visibility",
        "seo-audit search-console-opportunities programmatic-pages ai-visibility citation-gaps "
        "answer-optimization brand-monitoring competitor-review landing-page-audit",
    ),
    "creative": (
        "Creative and customer research",
        "customer-research message-testing video-brief creator-shortlist creative-fatigue "
        "content-repurposing email-sequence",
    ),
    "channels": (
        "Compare channels",
        "meta-ads-audit audience-overlap retargeting-window microsoft-search tiktok-ads reddit-ads "
        "channel-mix attribution conversion-paths",
    ),
}


def archive(files):
    stream = BytesIO()
    with ZipFile(stream, "w") as output:
        for filename, data in sorted(files.items()):
            info = ZipInfo(filename, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            output.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    return stream.getvalue()


def assemble():
    sources = ROOT / "skills"
    folders = {p.parent.name for p in sources.glob("*/SKILL.md")}
    used = set()
    index = [
        "# Choose a marketing skill",
        "",
        "Open a workflow for the inputs, decision rules and a worked example. "
        "Each pack works independently. [Installation](README.md#install) · "
        "[All skills](downloads/all-skills.zip) · [Individual ZIP files](downloads/individual-skills.zip)",
        "",
    ]
    combined, singles, products = {}, {}, {}
    for slug, (label, members) in PACKS.items():
        pack = {}
        index += [
            f"## {label}",
            "",
            f"[Download this pack](downloads/{slug}.zip)",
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
            folder = sources / name
            files = {}
            for path in sorted(folder.rglob("*")):
                if path.is_symlink():
                    raise ValueError(f"Unexpected symlink: {path}")
                if path.is_file() and path.suffix in {
                    ".md",
                    ".csv",
                    ".py",
                    ".json",
                    ".txt",
                    ".tsv",
                }:
                    files[path.relative_to(sources).as_posix()] = path.read_bytes()
            title = next(
                line[2:]
                for line in (folder / "SKILL.md").read_text().splitlines()
                if line.startswith("# ")
            )
            index.append(f"| [{key}](skills/{name}/SKILL.md) | {title} |")
            pack.update(files)
            singles[name + ".zip"] = archive(files)
        index.append("")
        products[f"downloads/{slug}.zip"] = archive(pack)
        combined.update(pack)
    if folders != used:
        raise ValueError(f"Unlisted skills: {folders - used}")
    products["downloads/all-skills.zip"] = archive(combined)
    products["downloads/individual-skills.zip"] = archive(singles)
    products["CATALOG.md"] = ("\n".join(index)).encode()
    return products


if __name__ == "__main__":
    for name, content in assemble().items():
        path = ROOT / name
        if "--check" in sys.argv:
            if path.read_bytes() != content:
                raise SystemExit(f"Rebuild {name} with python3 scripts/package.py")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(content)
        print(name, len(content))
