from pathlib import Path
from runpy import run_path
import unittest

tag = run_path(
    str(
        Path(__file__).resolve().parents[1]
        / "skills/marketing-utm-builder/scripts/tag.py"
    )
)["tag"]
values = dict(source="newsletter", medium="email", campaign="spring-service")


class TagTest(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(
            tag(
                "https://shop.example/brakes?lang=en#book",
                **values,
                content="brake-test",
            ),
            "https://shop.example/brakes?lang=en&utm_source=newsletter&utm_medium=email"
            "&utm_campaign=spring-service&utm_content=brake-test#book",
        )

    def test_reject_collisions(self):
        for suffix in (
            "?UTM_SOURCE=test",
            "?%75tm_medium",
            "?gclid=example",
            "?email=abc",
        ):
            with self.assertRaises(ValueError):
                tag("https://shop.example/" + suffix, **values)

    def test_codes(self):
        for term in ("", "Two Words", "a&b"):
            with self.assertRaises(ValueError):
                tag("https://shop.example", **values, term=term)

    def test_https(self):
        for link in (
            "http://shop.example",
            "https://a@shop.example",
            "https://bad host",
        ):
            with self.assertRaises(ValueError):
                tag(link, **values)
