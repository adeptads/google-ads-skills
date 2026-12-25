import importlib.util
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
import unittest
from unittest import mock
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
FREE = "adeptads-marketing-skills"
SKIPPED = {"dist", "node_modules"}

spec = importlib.util.spec_from_file_location("package", ROOT / "scripts" / "package.py")
package = importlib.util.module_from_spec(spec)
spec.loader.exec_module(package)


def read_json(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def repo_files():
    for path in ROOT.rglob("*"):
        parts = path.relative_to(ROOT).parts
        if parts[0] in SKIPPED or any(p in {".git", ".venv"} for p in parts):
            continue
        if path.is_file():
            yield path


class LibraryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.products, cls.catalog = package.assemble()

    def open(self, name):
        return ZipFile(BytesIO(self.products[name]))

    def plugins(self):
        return [name for name in self.products if name != "individual-skills.zip"]

    def test_routing(self):
        for skill in SKILLS.iterdir():
            with self.subTest(skill=skill.name):
                text = (skill / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\nname: " + skill.name + "\n"))
                self.assertRegex(text, r"\ndescription: .{40,}\n---\n")
                self.assertIn(f"skills/{skill.name}/SKILL.md", self.catalog)

    def test_catalog_is_current(self):
        self.assertEqual((ROOT / "CATALOG.md").read_text(encoding="utf-8"), self.catalog)
        for name in self.products:
            self.assertIn(f"{package.DOWNLOADS}/{name})", self.catalog)

    def test_relative_links(self):
        pages = [
            p
            for p in repo_files()
            if p.suffix == ".md"
            and not any(s.startswith(".") for s in p.relative_to(ROOT).parts)
        ]
        self.assertIn(ROOT / "README.md", pages)
        for doc in pages:
            for ref in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if ref.startswith(("https://", "#")):
                    continue
                with self.subTest(page=doc.name, link=ref):
                    path = (doc.parent / ref.split("#")[0]).resolve()
                    self.assertIn(ROOT, path.parents)
                    self.assertTrue(path.exists(), str(path))

    def test_individual_archives(self):
        with self.open("all-skills.zip") as full, self.open("individual-skills.zip") as singles:
            names = {p.name + ".zip" for p in SKILLS.iterdir()}
            self.assertEqual(set(singles.namelist()), names | {"README.txt"})
            guide = singles.read("README.txt").decode("utf-8")
            unpacked = set()
            for filename in sorted(names):
                self.assertIn(filename, guide)
                name = Path(filename).stem
                with ZipFile(BytesIO(singles.read(filename))) as bundle:
                    self.assertIn(name + "/SKILL.md", bundle.namelist())
                    for path in bundle.namelist():
                        self.assertTrue(path.startswith(name + "/"))
                        self.assertNotIn("..", Path(path).parts)
                        self.assertEqual(bundle.read(path), (SKILLS / path).read_bytes())
                        self.assertEqual(full.read("skills/" + path), bundle.read(path))
                        unpacked.add("skills/" + path)
            self.assertEqual(
                unpacked, {n for n in full.namelist() if n.startswith("skills/")}
            )

    def test_topic_packs(self):
        paths = set()
        for slug in package.PACKS:
            with self.open(slug + ".zip") as pack:
                self.assertIsNone(pack.testzip())
                skills = {n for n in pack.namelist() if n.startswith("skills/")}
                self.assertFalse(paths & skills)
                paths |= skills
        with self.open("all-skills.zip") as full:
            self.assertEqual({n for n in full.namelist() if n.startswith("skills/")}, paths)

    def test_plugin_archives(self):
        names = set()
        for filename in self.plugins():
            slug = Path(filename).stem
            with self.subTest(archive=filename), self.open(filename) as bundle:
                files = bundle.namelist()
                self.assertEqual(len(files), len(set(files)))
                details = json.loads(bundle.read(".claude-plugin/plugin.json"))
                expected = FREE if slug == "all-skills" else f"{FREE}-{slug}"
                self.assertEqual(details["name"], expected)
                self.assertRegex(details["name"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertEqual(details["version"], read_json("plugin.json")["version"])
                self.assertGreater(len(details["description"]), 40)
                names.add(details["name"])

                keys = (
                    [k for _, _, members in package.PACKS.values() for k in members.split()]
                    if slug == "all-skills"
                    else package.PACKS[slug][2].split()
                )
                found = {n.split("/")[1] for n in files if n.endswith("/SKILL.md")}
                self.assertEqual(
                    {re.sub(r"^(google-ads|marketing)-", "", n) for n in found}, set(keys)
                )
                self.assertEqual(len(found), len(keys))

                for name in set(files) - {".claude-plugin/plugin.json"}:
                    self.assertNotIn("..", Path(name).parts)
                    self.assertIn(name.split("/")[0], {"skills", "agents", "LICENSE"})
                    self.assertEqual(bundle.read(name), (ROOT / name).read_bytes())
        self.assertEqual(len(names), len(package.PACKS) + 1)

    def test_specialists_ship_with_the_skills_that_name_them(self):
        agents = {p.name for p in (ROOT / "agents").glob("*.md")}
        for filename in self.plugins():
            with self.subTest(archive=filename), self.open(filename) as bundle:
                text = b"".join(
                    bundle.read(n) for n in bundle.namelist() if n.endswith("SKILL.md")
                ).decode("utf-8")
                shipped = {Path(n).name for n in bundle.namelist() if n.startswith("agents/")}
                self.assertEqual(shipped, {a for a in agents if Path(a).stem in text})
                if filename in {"all-skills.zip", "create.zip"}:
                    self.assertEqual(shipped, agents)

    def test_builds_are_reproducible(self):
        self.assertEqual(package.assemble(), (self.products, self.catalog))

    def test_manifests_agree(self):
        claude, shared = read_json(".claude-plugin/plugin.json"), read_json("plugin.json")
        self.assertEqual(claude, shared)
        self.assertEqual(claude["name"], FREE)
        self.assertTrue(package.release_notes("v" + claude["version"]).strip())
        for name in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            with self.subTest(marketplace=name):
                market = read_json(name)
                self.assertEqual(market["name"], "adeptads-marketing")
                entries = {p["name"]: p for p in market["plugins"]}
                self.assertEqual(set(entries), {FREE, "adeptads-google-ads"})
                self.assertEqual(
                    entries["adeptads-google-ads"]["source"]["url"],
                    "https://github.com/adeptads/agent-skills.git",
                )
                for entry in entries.values():
                    self.assertIn(entry.get("version"), {None, claude["version"]})

    def test_release_needs_matching_tag_and_notes(self):
        version = read_json("plugin.json")["version"]
        for tag in (version, "v0.0.1", "v" + version + ".1", ""):
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                package.release_notes(tag)
        notes = package.release_notes("v" + version)
        self.assertNotIn("\n## ", "\n" + notes)
        with mock.patch.object(
            package, "manifest", return_value={"version": "9.9.9"}
        ), self.assertRaises(ValueError):
            package.release_notes("v9.9.9")

    def test_free_plugin_has_no_server(self):
        self.assertNotIn("mcpServers", read_json("plugin.json"))
        names = {p.name for p in repo_files()}
        for filename in self.plugins():
            with self.open(filename) as bundle:
                names |= {Path(n).name for n in bundle.namelist()}
        self.assertFalse(names & {".mcp.json", "mcp.json"})

    def test_no_binaries_outside_dist(self):
        found = [str(p) for p in repo_files() if p.suffix.lower() in {".zip", ".pdf"}]
        self.assertEqual(found, [])
        if not (ROOT / ".git").exists():
            self.skipTest("not a git checkout")
        tracked = subprocess.run(
            ["git", "ls-files", "dist"], cwd=ROOT, capture_output=True, text=True, check=True
        )
        self.assertEqual(tracked.stdout, "")


if __name__ == "__main__":
    unittest.main()
