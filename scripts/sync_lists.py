#!/usr/bin/env python3
"""Download enabled upstream Adblock feeds into lists/."""

import json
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


def fetch(url: str) -> bytes:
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
    if not rules or not any(DOMAIN_RULE.search(line) for line in rules[:1000]):
        raise ValueError("response does not look like an Adblock/domain list")
    return data if data.endswith(b"\n") else data + b"\n"


def convert_hosts_to_adblock(data: bytes, source: dict) -> bytes:
    domains = []
    for line in data.decode("utf-8-sig").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", "!")):
            continue
        match = HOSTS_LINE.fullmatch(stripped)
        if not match:
            raise ValueError(f"unexpected hosts-format line: {stripped[:100]}")
        for domain in match.group(1).split():
            if not re.fullmatch(r"[A-Za-z0-9*_.-]+", domain):
                raise ValueError(f"invalid domain in hosts feed: {domain!r}")
            domains.append(f"||{domain}^")
    if not domains:
        raise ValueError("hosts feed contains no valid domains")
    header = [
        f"! Title: {source['name']}",
        f"! Original maintainer: {source.get('maintainer', 'upstream contributor')}",
        f"! Source: {source['url']}",
        "! Source format: hosts; converted to Adblock format for this repository.",
        "",
    ]
    return ("\n".join(header + domains) + "\n").encode("utf-8")


def main() -> int:
    config = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    enabled = [item for item in config["sources"] if item.get("enabled")]
    seen = set()
    errors = []
    changed = []

    for source in enabled:
        name, filename, url = source["id"], source["file"], source["url"]
        relative = Path(filename)
        if (relative.is_absolute() or ".." in relative.parts or "\\" in filename
                or not filename.endswith(".txt") or filename in seen):
            errors.append(f"{name}: unsafe or duplicate output filename {filename!r}")
            continue
        seen.add(filename)
        destination = ROOT / "lists" / relative
        try:
            data = fetch(url)
            if source.get("input_format") == "hosts":
                data = convert_hosts_to_adblock(data, source)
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
    print(f"Synced {len(enabled)} enabled feeds; {len(changed)} changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
