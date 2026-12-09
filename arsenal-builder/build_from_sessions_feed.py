"""Turn a Black Hat Arsenal sessions.json feed into per-tool JSON files.

Every schedule page loads its data from a feed next to it:

    https://www.blackhat.com/<event>/arsenal/schedule/sessions.json
    https://www.blackhat.com/archive/<region>/<year>/arsenal/schedule/sessions.json

Cloudflare blocks plain HTTP clients, so save the feed from a browser and pass
the file here. Old "eu-25" style slugs redirect, sometimes to the NEXT event,
so the script refuses a feed whose session dates are not in the given year.

    python3 arsenal-builder/build_from_sessions_feed.py <feed.json> <Location> <Year> <slim-name>

e.g. ... sessions.json Europe 2026 eu-26

Writes a slim session list (title, abstract, speakers, tracks) to
arsenal-builder/Data/<Location>/<slim-name>_arsenal_schedule_index.html.json and
one file per tool to tools/<Location>/<Year>/. Sessions repeat across days, so
tools are deduped by name with speakers and tracks merged. Descriptions are the
raw abstracts with HTML removed and "Github URL" is "" - both are meant to be
reviewed afterwards. Then run scripts/normalize.py, scripts/validate.py and
AutoReadme.py.
"""
import html
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))
from normalize import canonical_dump, slug  # noqa: E402
from validate import CANONICAL_TRACKS  # noqa: E402

# Track names on the BH site drift between events. Map them to the canonical
# names used across this repo (same choices as the Asia/USA 2026 imports).
TRACK_ALIASES = {
    "WebAppSec": "Web AppSec",
    "Internet of Things": "Internet Of Things",
    "Malware": "Malware Defense",
    "Network": "Network Defense",
    "Digital Forensics": "Data Forensics/Incident Response",
    "Incident Response": "Data Forensics/Incident Response",
    "Threat Hunting": "Data Forensics/Incident Response",
    "Threat Hunting & Incident Response": "Data Forensics/Incident Response",
    "Threat Hunting and Incident Response": "Data Forensics/Incident Response",
}
# Site tracks with no canonical counterpart. Dropped when the tool has another
# track; otherwise the tool falls back to this one.
LOOSE_TRACKS = {"Risks", "Privacy"}
LOOSE_FALLBACK = "Vulnerability Assessment"


def strip_html(text):
    text = re.sub(r"<br\s*/?>|</p>|</li>|</div>", "\n", text or "", flags=re.I)
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    text = text.replace("\xa0", " ")
    return re.sub(r"\s*\n\s*", " ", text).strip()


def clean_tracks(raw):
    kept, loose = [], False
    for t in raw:
        t = TRACK_ALIASES.get(t, t)
        if t in LOOSE_TRACKS:
            loose = True
        elif t in CANONICAL_TRACKS:
            if t not in kept:
                kept.append(t)
        else:
            sys.exit(f"Unknown track {t!r}: add it to TRACK_ALIASES")
    return kept or ([LOOSE_FALLBACK] if loose else [])


def main(feed_path, location, year, slim_name):
    feed = json.load(open(feed_path, encoding="utf-8"))
    people = {str(k): v for k, v in feed["speakers"].items()}
    sessions = [s for s in feed["sessions"].values()
                if s.get("type") == "Arsenal" and not int(s.get("cancelled") or 0)]

    years = {(s.get("time_start") or "")[:4] for s in sessions}
    if years != {year}:
        sys.exit(f"Feed session dates are in {sorted(years)}, expected {year}: wrong feed?")

    slim = []
    for s in sessions:
        names = []
        for ref in s.get("speakers") or []:
            p = people.get(str(ref.get("person_id")), {})
            name = " ".join(x.strip() for x in (p.get("first_name"), p.get("last_name")) if x and x.strip())
            if name and name not in names:
                names.append(name)
        slim.append({
            "tool_name": re.sub(r"\s+", " ", s["title"]).strip(),
            "tool_id": str(s["id"]),
            "speakers": names,
            "tracks": [t for t in (s.get("track_1"), s.get("track_2")) if t],
            "format": s.get("format"),
            "description": strip_html(s.get("description")),
        })
    slim.sort(key=lambda x: (x["tool_name"].lower(), x["tool_id"]))

    slim_path = os.path.join(REPO, "arsenal-builder", "Data", location,
                             f"{slim_name}_arsenal_schedule_index.html.json")
    os.makedirs(os.path.dirname(slim_path), exist_ok=True)
    with open(slim_path, "w", encoding="utf-8") as f:
        json.dump(slim, f, indent=2, ensure_ascii=False)
        f.write("\n")

    merged = {}
    for s in slim:
        entry = merged.setdefault(s["tool_name"], {
            "Tool Name": s["tool_name"], "Description": "", "Github URL": "",
            "Tracks": [], "Speakers": [], "Year": year, "Location": location,
        })
        entry["Tracks"] += [t for t in s["tracks"] if t not in entry["Tracks"]]
        entry["Speakers"] += [n for n in s["speakers"] if n not in entry["Speakers"]]
        if len(s["description"]) > len(entry["Description"]):
            entry["Description"] = s["description"]

    dest = os.path.join(REPO, "tools", location, year)
    if os.path.isdir(dest) and any(f.endswith(".json") for f in os.listdir(dest)):
        sys.exit(f"{dest} already has tools; refusing to overwrite")
    os.makedirs(dest, exist_ok=True)
    taken = set()
    for entry in merged.values():
        entry["Tracks"] = clean_tracks(entry["Tracks"])
        base = slug(entry["Tool Name"])
        name, n = base, 1
        while name in taken:
            n += 1
            name = f"{base}-{n}"
        taken.add(name)
        with open(os.path.join(dest, name + ".json"), "w", encoding="utf-8") as f:
            f.write(canonical_dump(entry))
    print(f"{location} {year}: {len(sessions)} sessions -> {len(merged)} tools in {dest}")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
