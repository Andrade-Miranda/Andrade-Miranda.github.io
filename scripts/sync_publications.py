"""Generate the Jekyll publication list from Gustavo's public ORCID record."""

import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from calendar import monthrange
from pathlib import Path
from urllib.parse import quote, urlsplit

API = "https://pub.orcid.org/v3.0/0000-0002-6499-5655"
OUTPUT = Path(__file__).resolve().parents[1] / "_data/publications.json"
PAPER_TYPES = {"journal-article", "conference-paper"}
# ORCID calls this proceedings contribution a 2027 book chapter. Crossref
# records its online publication on 2026-09-25 in the MICCAI 2026 proceedings.
PROCEEDINGS_DOI = ("doi", "10.1007/978-3-032-38189-7_2")
# HAL records for workshop papers not yet in the public ORCID feed.
WORKSHOP_PAPERS = (
    ((2026, 9, 28), "Towards Virtual Biopsy in Ovarian Cancer Through MRI-WSI Registration",
     "hal-05751445", "MICCAI 2026 — MISO Workshop"),
    ((2026, 9, 27), "AgentQC: Policy-Constrained Agentic Assessment of Task-Aware Reliability in Medical Imaging Datasets",
     "hal-05756257", "MICCAI 2026 — 2nd Agentic AI for Medicine Workshop"),
)


def fetch(path):
    result = subprocess.check_output([
        "curl", "--fail", "--silent", "--show-error", "--max-time", "25",
        "--header", "Accept: application/vnd.orcid+xml", f"{API}/{path}",
    ])
    return ET.fromstring(result)


def text(node, path):
    return " ".join((node.findtext(path) or "").split())


def identifiers(node):
    for item in node.findall("{*}external-ids/{*}external-id"):
        if text(item, "{*}external-id-relationship") != "self":
            continue
        kind = text(item, "{*}external-id-type")
        value = (text(item, "{*}external-id-normalized") or
                 text(item, "{*}external-id-value")).lower()
        if kind == "doi" and re.fullmatch(r"10\.\d{4,9}/\S+", value):
            yield kind, value
        elif kind == "hal" and re.fullmatch(r"[a-z][a-z0-9-]*-\d+(?:v\d+)?", value):
            yield kind, re.sub(r"v\d+$", "", value)


def date_parts(work):
    parts = []
    for name, upper in (("year", 9999), ("month", 12), ("day", 31)):
        value = text(work, f"{{*}}publication-date/{{*}}{name}")
        parts.append(int(value) if re.fullmatch(r"[0-9]{1,4}", value) and 0 < int(value) <= upper else 0)
    return tuple(parts)


def earliest_date(parts):
    year, month, day = parts
    if not year:
        return 0
    if not month or day > monthrange(year, month)[1]:
        day = 0
    return year * 10000 + (month or 1) * 100 + (day or 1)


def public_url(value):
    try:
        url = urlsplit(value)
        if url.scheme == "https" and url.hostname and not url.username and not url.password:
            return value
    except ValueError:
        pass
    return ""


def collect(root):
    if root.tag != "{http://www.orcid.org/ns/activities}works":
        raise ValueError("unexpected ORCID works response")
    rows = []
    seen = set()
    for group in root.findall("{*}group"):
        candidates = [work for work in group.findall("{*}work-summary")
                      if text(work, "{*}title/{*}title") and (
                          text(work, "{*}type") in PAPER_TYPES or PROCEEDINGS_DOI in identifiers(work))]
        if not candidates:
            continue
        # ORCID returns the preferred version first. Fill missing metadata from alternatives.
        preferred = candidates[0]
        ids = list(dict.fromkeys(key for node in [*candidates, group] for key in identifiers(node)))
        if seen.intersection(ids):
            seen.update(ids)
            continue
        seen.update(ids)
        urls = dict(reversed(ids))
        if "doi" in urls:
            link = "https://doi.org/" + quote(urls["doi"], safe="/")
        elif "hal" in urls:
            link = "https://hal.science/" + urls["hal"]
        else:
            link = next((url for work in candidates if (url := public_url(text(work, "{*}url")))), "")
        date = next((date for work in candidates if (date := date_parts(work))[0]), (0, 0, 0))
        paper_type = text(preferred, "{*}type")
        venue = next((venue for work in candidates if (venue := text(work, "{*}journal-title"))), "")
        if PROCEEDINGS_DOI in ids:
            date = (2026, 9, 25)
            paper_type = "conference-paper"
            venue = "MICCAI 2026"
        rows.append((date, {
            "title": text(preferred, "{*}title/{*}title"),
            "year": str(date[0]) if date[0] else "",
            "url": link,
            "published_from": earliest_date(date),
            "date_precision": "day" if date[1] and date[2] else "month" if date[1] else "year",
            "type": paper_type,
            "venue": venue,
        }))
    if not rows:
        raise ValueError("no eligible papers returned by ORCID; keeping the existing snapshot")
    # Prefer the verified HAL entry if a weekly refresh later imports the same work.
    for date, title, hal_id, venue in WORKSHOP_PAPERS:
        url = f"https://hal.science/{hal_id}"
        rows = [row for row in rows if row[1]["title"].casefold() != title.casefold()
                and re.sub(r"v\d+$", "", row[1]["url"].rstrip("/")) != url]
        rows.append((date, {
            "title": title,
            "year": str(date[0]),
            "url": url,
            "published_from": earliest_date(date),
            "date_precision": "day",
            "type": "workshop-paper",
            "venue": venue,
        }))
    return sorted(rows, key=lambda row: (*(-part for part in row[0]), row[1]["title"].casefold()))


def sync(output=OUTPUT):
    rows = collect(fetch("works"))
    data = json.dumps([paper for _, paper in rows], ensure_ascii=False, indent=2) + "\n"
    if not output.exists() or output.read_text(encoding="utf-8") != data:
        output.write_text(data, encoding="utf-8")
    return len(rows)


if __name__ == "__main__":
    try:
        print(f"ORCID snapshot: {sync()} publications")
    except (OSError, ValueError, ET.ParseError, subprocess.CalledProcessError) as error:
        print(f"Publication sync failed: {error}", file=sys.stderr)
        sys.exit(1)
