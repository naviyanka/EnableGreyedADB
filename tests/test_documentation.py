"""Check community documentation without an Android SDK."""
import json
from pathlib import Path
import re
import unicodedata
import unittest
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
COMMUNITY_DOCS = (
    "README.md", "CHANGELOG.md", "SECURITY.md", ".github/CONTRIBUTING.md",
    "devices/README.md", "EXPLOIT_METHODOLOGY.md", "skyworth-hy0001/README.md",
)
STATUS_LABELS = {
    "historical_reproduction": "Historical reproduction",
    "community_discovery": "Community discovery",
    "reported_failure": "Reported failure",
    "unsupported_configuration": "Unsupported configuration",
}
EVIDENCE_URL = re.compile(
    r"https://github\.com/naviyanka/EnableGreyedADB/"
    r"(?:issues/[1-9]\d*(?:#issuecomment-[1-9]\d*)?|blob/[0-9a-f]{40}/[^#\s]+)"
)
LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*<?([^\s)>]+)>?(?:\s+[^)\n]*)?\)")
REFERENCE = re.compile(r"(?m)^\s{0,3}\[[^\]\n]+\]:\s*<?([^\s>]+)>?")


def markdown_prose(text):
    """Exclude fenced examples and inline code when inspecting links."""
    pattern = r"(?ms)^ {0,3}(\x60{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$"
    text = re.sub(pattern, "", text)
    return re.sub(r"\x60[^\x60\n]+\x60", "", text)


def anchors(text):
    prose = markdown_prose(text)
    found = set(re.findall(r"""<a\s+(?:id|name)=["']([^"']+)["']""", prose))
    headings = re.finditer(
        r"(?m)^ {0,3}(?:#{1,6}\s+(.+?)\s*#*\s*$|([^\n]+)\n {0,3}(?:=+|-+)\s*$)",
        prose,
    )
    for match in headings:
        heading = match.group(1) or match.group(2)
        heading = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading)
        slug = "".join(
            c for c in heading.strip().lower()
            if c in "-_ " or unicodedata.category(c)[0] in "LMN"
        ).replace(" ", "-")
        candidate = slug
        number = 1
        while candidate in found:
            candidate = f"{slug}-{number}"
            number += 1
        found.add(candidate)
    return found


class DocumentationTests(unittest.TestCase):
    def test_internal_links_and_anchors(self):
        for name in COMMUNITY_DOCS:
            source = ROOT / name
            prose = markdown_prose(source.read_text(encoding="utf-8"))
            destinations = LINK.findall(prose) + REFERENCE.findall(prose)
            for destination in destinations:
                with self.subTest(source=name, destination=destination):
                    url = urlsplit(destination)
                    if url.scheme or url.netloc:
                        continue
                    path = unquote(url.path)
                    target = (
                        ROOT / path.lstrip("/") if path.startswith("/")
                        else source.parent / path if path else source
                    ).resolve()
                    self.assertTrue(target.is_relative_to(ROOT), "link escapes repository")
                    self.assertTrue(target.exists(), f"missing {target.relative_to(ROOT)}")
                    if url.fragment:
                        if target.is_dir():
                            target = target / "README.md"
                        self.assertEqual(target.suffix.lower(), ".md")
                        self.assertIn(
                            unquote(url.fragment),
                            anchors(target.read_text(encoding="utf-8")),
                        )

    def test_device_data_and_table(self):
        db = json.loads((ROOT / "devices/compatibility.json").read_text(encoding="utf-8"))
        self.assertEqual(db["schema_version"], 1)
        self.assertEqual(set(db["statuses"]), set(STATUS_LABELS))
        self.assertTrue(all(isinstance(v, str) and v.strip() for v in db["statuses"].values()))
        self.assertIsInstance(db["devices"], list)
        self.assertTrue(db["devices"])
        ids = set()
        rows = []
        document = (ROOT / "devices/README.md").read_text(encoding="utf-8")
        for device in db["devices"]:
            with self.subTest(device=device):
                for key in ("id", "model", "operator", "android", "hardware", "status", "observation"):
                    self.assertIsInstance(device[key], str)
                    self.assertTrue(device[key].strip())
                self.assertRegex(device["id"], r"^[a-z0-9]+(?:-[a-z0-9]+)+$")
                self.assertNotIn(device["id"], ids)
                ids.add(device["id"])
                self.assertIn(device["status"], db["statuses"])
                self.assertTrue(device["firmware"] is None or (
                    isinstance(device["firmware"], str) and device["firmware"].strip()
                ))
                self.assertEqual(device["current_revision_validation"], "not_validated")
                self.assertIsInstance(device["evidence"], list)
                self.assertTrue(device["evidence"])
                for evidence in device["evidence"]:
                    self.assertRegex(evidence["contributor"], r"^[A-Za-z0-9][A-Za-z0-9-]*$")
                    self.assertTrue(evidence["role"].strip())
                    self.assertIsNotNone(EVIDENCE_URL.fullmatch(evidence["url"]))
                    self.assertIn(f"]({evidence['url']})", document)
                firmware = device["firmware"] or "Unknown"
                status = STATUS_LABELS[device["status"]]
                rows.append(f"| {device['model']} | {device['android']} | {firmware} | {status} |")
        table = [line for line in document.splitlines() if line.startswith("| ")][2:]
        self.assertEqual(table, rows)

    def test_issue_forms(self):
        directory = ROOT / ".github/ISSUE_TEMPLATE"
        names = {"device-report", "bug-report", "feature-request", "research-contribution"}
        paths = sorted(directory.glob("*.yml"))
        self.assertTrue(names.issubset({path.stem for path in paths}))
        for path in paths:
            if path.stem == "config":
                continue
            with self.subTest(form=path.name):
                form = yaml.safe_load(path.read_text(encoding="utf-8"))
                for key in ("name", "description", "title"):
                    self.assertIsInstance(form[key], str)
                    self.assertTrue(form[key].strip())
                self.assertIsInstance(form["body"], list)
                ids = set()
                required_fields = 0
                for field in form["body"]:
                    if field["type"] == "markdown":
                        self.assertTrue(field["attributes"]["value"].strip())
                        continue
                    self.assertIn(field["type"], {"input", "textarea"})
                    field_id = field["id"]
                    self.assertRegex(field_id, r"^[a-z0-9_-]+$")
                    self.assertNotIn(field_id, ids)
                    ids.add(field_id)
                    self.assertTrue(field["attributes"]["label"].strip())
                    required = field["validations"]["required"]
                    self.assertIsInstance(required, bool)
                    required_fields += required
                self.assertGreater(required_fields, 0)
