#!/usr/bin/env python3
"""Check that all packages and install examples use the same version.

Japan Holidays releases the Java, Node.js, and Python packages together
under one version number. Run this before a release and in CI.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def first(pattern, path):
    match = re.search(pattern, read(path), re.MULTILINE)
    if match is None:
        raise ValueError(f"No version found in {path}")
    return match.group(1)


def all_matches(pattern, path):
    found = re.findall(pattern, read(path), re.MULTILINE)
    if not found:
        raise ValueError(f"No version found in {path}")
    return found


def main():
    lock = json.loads(read("packages/node/package-lock.json"))
    versions = {
        "packages/java/pom.xml": first(
            r"<artifactId>japan-holidays</artifactId>\s*<version>([^<]+)</version>",
            "packages/java/pom.xml",
        ),
        "packages/node/package.json": json.loads(read("packages/node/package.json"))["version"],
        "packages/node/package-lock.json": lock["version"],
        "packages/node/package-lock.json (packages)": lock["packages"][""]["version"],
        "packages/python/pyproject.toml": first(
            r'^version = "([^"]+)"', "packages/python/pyproject.toml"
        ),
    }
    examples = {
        "README.md": r"<version>([^<]+)</version>",
        "README.ja.md": r"jp\.kurashina:japan-holidays:([0-9][^`]*)`",
        "site/content/en/docs/1.getting-started.md": r"<version>([^<]+)</version>|jp\.kurashina:japan-holidays:([^\"]+)\"",
        "site/content/ja/docs/1.getting-started.md": r"<version>([^<]+)</version>|jp\.kurashina:japan-holidays:([^\"]+)\"",
        "site/app/pages/index.vue": r"<version>([^<]+)</version>",
    }
    for path, pattern in examples.items():
        for number, match in enumerate(all_matches(pattern, path), 1):
            value = next(part for part in match if part) if isinstance(match, tuple) else match
            versions[f"{path} (example {number})"] = value

    expected = versions["packages/java/pom.xml"]
    mismatched = {path: value for path, value in versions.items() if value != expected}
    if mismatched:
        lines = [f"Expected version {expected} everywhere, but found:"]
        lines += [f"  {path}: {value}" for path, value in sorted(mismatched.items())]
        print("\n".join(lines), file=sys.stderr)
        return 1
    print(f"All {len(versions)} version references are {expected}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
