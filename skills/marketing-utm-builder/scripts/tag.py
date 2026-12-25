"""Create one static campaign link without visiting the destination."""
import argparse
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

FIELDS = ("source", "medium", "campaign", "content", "term")


def tag(url, **values):
    parts = urlsplit(url)
    if (
        parts.scheme != "https"
        or not parts.hostname
        or parts.username is not None
        or any(c.isspace() or ord(c) < 32 for c in url)
        or "\\" in url
    ):
        raise ValueError("Use a public HTTPS URL without login details or whitespace")
    if parts.port == 0:
        raise ValueError("Invalid port")
    for key, _ in parse_qsl(parts.query, keep_blank_values=True):
        key = key.casefold()
        if key.startswith("utm_") or key in {
            "gclid",
            "gbraid",
            "wbraid",
            "msclkid",
            "fbclid",
            "token",
            "email",
            "signature",
            "x-amz-signature",
            "key",
            "access_token",
        }:
            raise ValueError("Existing tracking or private parameters require review")
    tags = {}
    for field in FIELDS:
        code = values.get(field)
        if code is None and field in ("term", "content"):
            continue
        if not re.fullmatch("[a-z0-9][a-z0-9_-]*", code or ""):
            raise ValueError("Use lowercase codes with digits, underscores or hyphens")
        tags["utm_" + field] = code
    query = "&".join(filter(None, (parts.query, urlencode(tags))))
    return urlunsplit(parts._replace(query=query))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    for key in FIELDS:
        parser.add_argument("--" + key, required=key in FIELDS[:3])
    try:
        print(tag(**vars(parser.parse_args())))
    except ValueError as error:
        parser.error(str(error))
