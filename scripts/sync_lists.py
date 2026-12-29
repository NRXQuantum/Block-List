#!/usr/bin/env python3
"""Sync configured feeds into lists/, skipping manually maintained feeds by default."""

import json
import argparse
import os
import re
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 100 * 1024 * 1024
DOMAIN_RULE = re.compile(r"(?:\|\|[A-Za-z0-9*_.-]+\^?|(?:^|\s)(?:0\.0\.0\.0|127\.0\.0\.1)\s+[A-Za-z0-9*_.-]+)")
HOSTS_LINE = re.compile(r"^\s*(?:0\.0\.0\.0|127\.0\.0\.1|::1)\s+(.+?)\s*$")


def fetch(url: str, input_format: str = "adblock") -> bytes:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "NRXQuantum-Block-List-Sync/1.0", "Accept": "text/plain,*/*"},
    )
    with urllib.request.urlopen(request, timeout=90) as response:
        if response.status != 200:
            raise ValueError(f"HTTP status {response.status}")
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError(f"response exceeds {MAX_BYTES} bytes")
    if not data.strip() or b"\x00" in data:
        raise ValueError("empty response or binary content")
    text = data.decode("utf-8-sig")
    sample = text.lstrip().lower()[:500]
    if sample.startswith(("<!doctype html", "<html", "<?xml")):
        raise ValueError("upstream returned a web page instead of a list")
    rules = [line.strip() for line in text.splitlines() if line.strip() and not line.lstrip().startswith(("!", "#"))]
    valid_rule = any(DOMAIN_RULE.search(line) for line in rules[:1000])
    if input_format == "domain-list":
        valid_rule = valid_rule or any(
            re.fullmatch(r"[A-Za-z0-9*_.-]+", line) for line in rules[:1000]
        )
    if not rules or not valid_rule:
        raise ValueError("response does not look like an Adblock/domain list")
    return data if data.endswith(b"\n") else data + b"\n"


def convert_to_adblock(data: bytes, source: dict, input_format: str) -> bytes:
    rules = []
    for line in data.decode("utf-8-sig").splitlines():
        stripped = line.strip()
        if not stripped:
            rules.append("")
            continue
        if stripped.startswith(("#", "!")):
            rules.append("! " + stripped.lstrip("#! "))
            continue
        if input_format == "hosts":
            match = HOSTS_LINE.fullmatch(stripped)
            if not match:
                raise ValueError(f"unexpected hosts-format line: {stripped[:100]}")
            domains = match.group(1).split()
        elif input_format == "domain-list":
            domains = [stripped]
        else:
            raise ValueError(f"unsupported input format: {input_format}")
        for domain in domains:
            if not re.fullmatch(r"[A-Za-z0-9*_.-]+", domain):
                raise ValueError(f"invalid domain in source feed: {domain!r}")
            rules.append(f"||{domain}^")
    if not any(rule.startswith("||") for rule in rules):
        raise ValueError("hosts feed contains no valid domains")
    header = [
        f"! Title: {source['name']}",
        f"! Original maintainer: {source.get('maintainer', 'upstream contributor')}",
        f"! Source: {source['url']}",
        f"! Source format: {input_format}; converted to Adblock format for this repository.",
        "",
    ]
    return ("\n".join(header + rules) + "\n").encode("utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source-id",
        help="sync one enabled source by ID, including a manually maintained feed",
    )
    parser.add_argument(
        "--include-manual",
        action="store_true",
        help="include enabled sources marked auto_update=false",
    )
    args = parser.parse_args()
    config = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    enabled = [item for item in config["sources"] if item.get("enabled")]
    manual = [item for item in enabled if not item.get("auto_update", True)]
    if args.source_id:
        selected = [item for item in enabled if item["id"] == args.source_id]
        if not selected:
            print(f"No enabled source found with ID: {args.source_id}", file=sys.stderr)
            return 2
    elif args.include_manual:
        selected = enabled
    else:
        selected = [item for item in enabled if item.get("auto_update", True)]
        if manual:
            ids = ", ".join(item["id"] for item in manual)
            print(f"Leaving manually maintained feeds unchanged: {ids}")
    seen = set()
    errors = []
    changed = []

    for source in selected:
        name, filename, url = source["id"], source["file"], source["url"]
        relative = Path(filename)
        if (relative.is_absolute() or ".." in relative.parts or "\\" in filename
                or not filename.endswith(".txt") or filename in seen):
            errors.append(f"{name}: unsafe or duplicate output filename {filename!r}")
            continue
        seen.add(filename)
        destination = ROOT / "lists" / relative
        try:
            input_format = source.get("input_format", "adblock")
            data = fetch(url, input_format)
            if input_format in ("hosts", "domain-list"):
                data = convert_to_adblock(data, source, input_format)
            if destination.exists() and destination.read_bytes() == data:
                print(f"unchanged {filename} ({len(data)} bytes)")
                continue
            destination.parent.mkdir(parents=True, exist_ok=True)
            fd, temporary = tempfile.mkstemp(prefix=f".{destination.name}.", dir=destination.parent)
            try:
                with os.fdopen(fd, "wb") as output:
                    output.write(data)
                os.replace(temporary, destination)
            finally:
                if os.path.exists(temporary):
                    os.unlink(temporary)
            changed.append(filename)
            print(f"updated {filename} ({len(data)} bytes)")
        except (urllib.error.URLError, TimeoutError, ValueError, OSError) as error:
            errors.append(f"{name} ({url}): {error}")

    if errors:
        print("Sync failed; review these source errors:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Synced {len(selected)} feeds; {len(changed)} changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
