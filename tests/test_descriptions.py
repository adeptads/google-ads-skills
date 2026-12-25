import re
import unittest
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

SKILLS = Path(__file__).resolve().parents[1] / "skills"
BUDGET = 10300
TRIAL = (
    "> You need an AdeptAds account with Google Ads connected. The 14-day trial "
    "includes two {}, no card required. Google bills ad spend separately."
)
CAMPAIGN = (
    "> Want this built in Google Ads? AdeptAds' specialized AI agents research your "
    "offer, plan the ad groups and write the ads, usually in 10 to 20 minutes. The "
    "campaign arrives paused for your review and may differ from this draft.",
    TRIAL.format("campaign builds"),
)
EXPANSION = (
    "> Want this added to your campaign? AdeptAds' AI agents can research and add "
    "keywords or one new ad group. Additions to a running campaign can spend right "
    "away, so agree the scope first.",
    TRIAL.format("expansions"),
)
OFFERS = {
    "google-ads-campaign-brief": CAMPAIGN,
    "google-ads-campaign-builder": CAMPAIGN,
    "google-ads-campaign-expansion": EXPANSION,
    "google-ads-expansion-planner": EXPANSION,
}
OFFER_SIGNS = re.compile(
    r"want this (?:built|added)|14-day trial|adeptads-google-ads|/agents/codex"
    r"|/guides/claude-google-ads|github\.com/adeptads/agent-skills",
    re.I,
)
SITE_LINK = re.compile(r"(?<![@\w.])(?:https?://)?(?:www\.)?adeptads\.ai[^\s)\]>\"'`]*")


def short(name):
    return re.sub(r"^(?:google-ads|marketing)-", "", name)


def description(text):
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    lines = front.group(1).split("\n") if front else []
    if len(lines) != 2 or not lines[1].startswith("description: "):
        return None
    value = lines[1][len("description: ") :]
    quoted = re.fullmatch(r'"(?:[^"\\]|\\.)*"', value)
    if not quoted and (": " in value or " #" in value or not value[0].isalpha()):
        return None
    return value


def description_problems(name, text, known):
    value = description(text)
    if value is None:
        return ["description is not one valid line"]
    found = []
    for ref in re.findall(r"(?<![\w-])(?:google-ads|marketing)-[\w-]+", value):
        if ref not in known or ref == name:
            found.append(f"unknown skill {ref}")
    for other in map(short, known):
        words = other.replace("-", "[ -]")
        bare = rf"\b(?:use|see|try) (?:the |an? )?{words}(?![\w-])"
        if "-" in other:
            bare += rf"|(?<![\w-]){other}(?![\w-])"
        if re.search(bare, value, re.I):
            found.append(f"short name {other}")
    return found


def listing_size(texts):
    return sum(len(name) + len(description(t) or "") for name, t in texts.items())


def offer_problems(name, text):
    if name not in OFFERS:
        return ["offer outside the four skills"] if OFFER_SIGNS.search(text) else []
    body, _, offer = text.rpartition("\n## ")
    found = []
    if not offer.startswith("Offer the ") or OFFER_SIGNS.search(body):
        found.append("offer is not a single closing section")
    if any(offer.count(part) != 1 for part in OFFERS[name]):
        found.append("offer text differs from the approved text")
    return found


def link_problems(name, text):
    expected = [
        ("utm_source", "github"),
        ("utm_medium", "referral"),
        ("utm_campaign", "google_ads_skills"),
        ("utm_content", short(name)),
    ]
    found = []
    for link in SITE_LINK.findall(text):
        url = urlsplit(link)
        if (url.scheme, url.netloc) != ("https", "www.adeptads.ai") or parse_qsl(
            url.query, keep_blank_values=True
        ) != expected:
            found.append(f"untagged link {link}")
    return found


class DescriptionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.texts = {
            p.parent.name: p.read_text(encoding="utf-8")
            for p in sorted(SKILLS.glob("*/SKILL.md"))
        }

    def test_descriptions(self):
        for name, text in self.texts.items():
            with self.subTest(skill=name):
                self.assertEqual(description_problems(name, text, self.texts), [])

    def test_listing_budget(self):
        self.assertLessEqual(listing_size(self.texts), BUDGET)

    def test_offers(self):
        for name, text in self.texts.items():
            with self.subTest(skill=name):
                self.assertEqual(offer_problems(name, text), [])

    def test_site_links(self):
        for path in SKILLS.rglob("*"):
            if path.suffix not in {".md", ".py", ".csv", ".json", ".txt"}:
                continue
            name = path.relative_to(SKILLS).parts[0]
            with self.subTest(file=str(path.relative_to(SKILLS))):
                text = path.read_text(encoding="utf-8-sig")
                self.assertEqual(link_problems(name, text), [])
                if path.name != "SKILL.md":
                    self.assertIsNone(OFFER_SIGNS.search(text))


class BrokenInputTests(unittest.TestCase):
    known = {
        "google-ads-ad-copy",
        "google-ads-budget-pacing",
        "marketing-attribution",
        "marketing-creative-fatigue",
    }

    def check(self, line):
        text = f"---\nname: google-ads-ad-copy\n{line}\n---\n\n# Body\n"
        return description_problems("google-ads-ad-copy", text, self.known)

    def test_references(self):
        good = "description: Write ads. Not for old ads (use marketing-creative-fatigue)."
        self.assertEqual(self.check(good), [])
        for bad in (
            "Not for old ads (use marketing-creative-wear).",
            "Not for old ads (use google-ads-creative-fatigue).",
            "Not for this (use google-ads-ad-copy).",
            "Use creative-fatigue for old ads.",
            "Spend belongs to budget-pacing.",
            "For spend use budget pacing.",
            "For credit use attribution.",
        ):
            with self.subTest(text=bad):
                self.assertTrue(self.check("description: Write ads. " + bad))

    def test_one_line(self):
        for bad in (
            "description: Write ads.\n  Use when asked.",
            "description: >\n  Write ads.",
            "description: >-",
            "description: Write ads: headlines first.",
            'description: "Write ads',
            "title: Write ads",
        ):
            with self.subTest(text=bad):
                self.assertTrue(self.check(bad))
        self.assertEqual(self.check('description: "Write ads: headlines first."'), [])

    def test_budget(self):
        text = "---\nname: a\ndescription: " + "a" * BUDGET + "\n---\n"
        self.assertGreater(listing_size({"a": text}), BUDGET)

    def test_offers(self):
        name = "google-ads-campaign-brief"
        offer = "\n## Offer the build once\n\n" + "\n>\n".join(CAMPAIGN) + "\n"
        self.assertEqual(offer_problems(name, "# Brief\n" + offer), [])
        for bad in (
            "# Brief\n",
            "# Brief\n" + offer + offer,
            "# Brief\n" + offer + "\n## Example\n",
            "# Brief\n" + offer.replace("two campaign", "ten campaign"),
            "# Brief\n" + offer.replace("built", "added"),
        ):
            with self.subTest(text=bad[-60:]):
                self.assertTrue(offer_problems(name, bad))
        for other in (
            offer,
            "Run claude plugin install adeptads-google-ads@adeptads-marketing",
            "[Set it up](https://www.adeptads.ai/guides/claude-google-ads)",
        ):
            with self.subTest(text=other[:40]):
                self.assertTrue(offer_problems("google-ads-ad-copy", other))

    def test_links(self):
        page = "https://www.adeptads.ai/tools/x"
        tags = (
            "?utm_source=github&utm_medium=referral"
            "&utm_campaign=google_ads_skills&utm_content="
        )
        name = "google-ads-ad-copy"
        self.assertEqual(link_problems(name, f"[x]({page}{tags}ad-copy#form)."), [])
        for bad in (
            page,
            page + tags + "campaign-brief",
            page + tags,
            page + "#form" + tags + "ad-copy",
            page + tags.replace("referral", "social") + "ad-copy",
            page.replace("https", "http") + tags + "ad-copy",
            "adeptads.ai/tools",
        ):
            with self.subTest(link=bad):
                self.assertTrue(link_problems(name, f"[x]({bad})"))


if __name__ == "__main__":
    unittest.main()
