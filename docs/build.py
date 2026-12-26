#!/usr/bin/env python3
"""Generate the device-explorer cards and Dataset JSON-LD in index.html
from the single source of truth: ../devices/compatibility.json.

Run from the docs/ directory after the dataset changes:
    python3 build.py

Idempotent: it only rewrites the content between the marker comments.
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "devices" / "compatibility.json"
INDEX = HERE / "index.html"
SITE = "https://naviyanka.github.io/EnableGreyedADB/"

LABELS = {
    "historical_reproduction": "Historical reproduction",
    "community_discovery": "Community discovery",
    "reported_failure": "Reported failure",
    "unsupported_configuration": "Unsupported",
}


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def replace_between(text: str, start: str, end: str, payload: str) -> str:
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(text):
        raise SystemExit(f"markers not found: {start} .. {end}")
    return pattern.sub(start + "\n" + payload + "\n      " + end, text)


def card(dev: dict) -> str:
    status = dev["status"]
    label = LABELS.get(status, status)
    fw = dev.get("firmware") or "Unknown"
    search = " ".join([
        dev["model"], "android " + str(dev["android"]), fw, label,
        dev.get("operator", ""), dev["id"],
    ])
    ev = []
    for e in dev.get("evidence", []):
        ev.append(
            '          <a href="{url}" rel="noopener" title="{role}">'
            '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true" '
            'style="width:14px;height:14px;flex:none">'
            '<path d="M8 0C3.58 0 0 3.58 0 8a8 8 0 0 0 5.47 7.59c.4.07.55-.17.55-.38v-1.33'
            'c-2.23.49-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.06-.49.06-.49.8.06 '
            '1.23.83 1.23.83.71 1.22 1.87.87 2.33.66.07-.52.28-.87.5-1.07-1.78-.2-3.64-.89-3.64-3.95 '
            '0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0'
            'c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.28.82 2.15 0 3.07-1.87 '
            '3.75-3.65 3.95.29.25.54.73.54 1.48v2.2c0 .21.15.46.55.38A8 8 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/>'
            '</svg>@{who}</a>'.format(url=esc(e["url"]), role=esc(e["role"]), who=esc(e["contributor"]))
        )
    return (
        '      <article class="device reveal" data-status="{status}" data-search="{search}">\n'
        '        <div class="device-top">\n'
        '          <h3>{model}</h3>\n'
        '          <span class="badge {status}">{label}</span>\n'
        '        </div>\n'
        '        <div class="meta">\n'
        '          <span><b>Android</b> {android}</span>\n'
        '          <span><b>Firmware</b> {fw}</span>\n'
        '          <span><b>Operator</b> {operator}</span>\n'
        '        </div>\n'
        '        <p class="obs">{obs}</p>\n'
        '        <div class="evidence">\n{ev}\n        </div>\n'
        '      </article>'
    ).format(
        status=esc(status), search=esc(search), model=esc(dev["model"]),
        label=esc(label), android=esc(dev["android"]), fw=esc(fw),
        operator=esc(dev.get("operator", "—")), obs=esc(dev["observation"]),
        ev="\n".join(ev),
    )


def dataset_jsonld(db: dict) -> str:
    models = [d["model"] for d in db["devices"]]
    obj = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": "Airtel Xstream set-top box ADB / USB-debugging compatibility",
        "description": "Community-maintained compatibility records for enabling greyed-out USB "
                       "debugging (ADB) on Airtel Xstream Android TV set-top boxes, by model and "
                       "firmware, with evidence status from historical reproduction to reported failure.",
        "url": SITE + "#devices",
        "keywords": ["Airtel Xstream", "ADB", "USB debugging", "Android TV", "set-top box",
                     "device compatibility"] + models,
        "license": "https://spdx.org/licenses/MIT.html",
        "isAccessibleForFree": True,
        "creator": {"@type": "Organization", "name": "EnableGreyedADB community",
                    "url": "https://github.com/naviyanka/EnableGreyedADB"},
        "distribution": [{
            "@type": "DataDownload",
            "encodingFormat": "application/json",
            "contentUrl": "https://raw.githubusercontent.com/naviyanka/EnableGreyedADB/master/devices/compatibility.json",
        }],
    }
    return '<script type="application/ld+json">\n' + json.dumps(obj, indent=2) + "\n</script>"


def main() -> None:
    db = json.loads(DATA.read_text(encoding="utf-8"))
    text = INDEX.read_text(encoding="utf-8")
    cards = "\n".join(card(d) for d in db["devices"])
    text = replace_between(text, "<!-- DEVICES:START -->", "<!-- DEVICES:END -->", cards)
    text = text.replace("      <!-- DEVICES:START -->", "      <!-- DEVICES:START -->")
    text = replace_between(
        text, "<!-- DATASET-JSONLD:START -->", "<!-- DATASET-JSONLD:END -->",
        dataset_jsonld(db),
    )
    INDEX.write_text(text, encoding="utf-8")
    print(f"injected {len(db['devices'])} devices into {INDEX.name}")


if __name__ == "__main__":
    main()
