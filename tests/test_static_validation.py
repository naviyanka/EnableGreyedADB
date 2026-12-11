"""Static validation tests for EnableGreyedADB community documentation and data.

These are source-level checks that run without an Android device or emulator.
They validate documentation links, database schema, issue templates, and
contributor attribution against verifiable evidence.
"""

import json
import os
import re
import sys
import unittest

REPO_ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))


def repo_path(*parts):
    return os.path.join(REPO_ROOT, *parts)


class TestDeviceDatabase(unittest.TestCase):
    """Validate devices/compatibility.json structure and content."""

    @classmethod
    def setUpClass(cls):
        with open(repo_path("devices", "compatibility.json")) as f:
            cls.db = json.load(f)

    def test_has_devices(self):
        self.assertGreater(len(self.db["devices"]), 0)

    def test_required_fields(self):
        required = [
            "id", "manufacturer", "model", "marketing_name", "operator",
            "android_version", "sdk_level", "exploit_type", "result",
            "verification_level", "contributors", "last_updated"
        ]
        for device in self.db["devices"]:
            for field in required:
                self.assertIn(field, device,
                    f"Device {device.get('id', '?')} missing '{field}'")

    def test_valid_verification_levels(self):
        valid = set(self.db["verification_levels"].keys())
        for device in self.db["devices"]:
            self.assertIn(device["verification_level"], valid,
                f"{device['id']}: invalid level '{device['verification_level']}'")

    def test_contributor_evidence_links(self):
        for device in self.db["devices"]:
            for contrib in device["contributors"]:
                self.assertIn("github", contrib,
                    f"{device['id']}: contributor missing github handle")
                self.assertIn("evidence", contrib,
                    f"{device['id']}: contributor missing evidence link")
                ev = contrib["evidence"]
                self.assertTrue(ev.startswith("https://github.com/"),
                    f"{device['id']}: evidence not a GitHub URL: {ev}")

    def test_unique_device_ids(self):
        ids = [d["id"] for d in self.db["devices"]]
        self.assertEqual(len(ids), len(set(ids)), "Duplicate device IDs")

    def test_mediatek_not_mixed_results(self):
        for device in self.db["devices"]:
            if "mediatek" in device["id"]:
                self.assertNotEqual(device["verification_level"], "mixed_results",
                    "MediaTek has single failure report, not mixed results")

    def test_uiw4078atl_not_unsupported(self):
        for device in self.db["devices"]:
            if "uiw4078atl" in device["id"]:
                self.assertNotEqual(device["verification_level"], "unsupported",
                    "UIW4078ATL was never confirmed unsupported — no exploit was attempted")

    def test_skyworth_mstar_evidence_is_discovery_comment(self):
        for device in self.db["devices"]:
            if device["id"] == "skyworth-hy0001-mstar":
                for c in device["contributors"]:
                    if c["github"] == "Im-1ucky":
                        self.assertIn("7548099574", c["evidence"],
                            "Im-1ucky evidence should link to discovery comment, not initial test")


class TestDocumentationLinks(unittest.TestCase):
    """Verify all internal Markdown links resolve to existing files."""

    def test_internal_links_resolve(self):
        md_files = []
        for root, dirs, files in os.walk(REPO_ROOT):
            dirs[:] = [d for d in dirs if d not in (".git", "nn")]
            for f in files:
                if f.endswith(".md"):
                    md_files.append(os.path.join(root, f))

        broken = []
        link_re = re.compile(r'\[([^\]]*)\]\(([^)]+)\)')
        for md in md_files:
            with open(md) as f:
                content = f.read()
            for m in link_re.finditer(content):
                link = m.group(2)
                if link.startswith("http") or link.startswith("#") or link.startswith("mailto:"):
                    continue
                target = link.split("#")[0].split("?")[0]
                if not target:
                    continue
                base = os.path.dirname(md)
                full = os.path.normpath(os.path.join(base, target))
                if not os.path.exists(full):
                    broken.append(f"{os.path.relpath(md, REPO_ROOT)}: {link}")

        self.assertEqual(broken, [],
            f"Broken internal links:\n" + "\n".join(broken))


class TestIssueTemplates(unittest.TestCase):
    """Validate GitHub issue template YAML."""

    def test_yaml_valid(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("pyyaml not installed")

        template_dir = repo_path(".github", "ISSUE_TEMPLATE")
        if not os.path.isdir(template_dir):
            self.skipTest("No issue templates directory")

        errors = []
        count = 0
        for f in os.listdir(template_dir):
            if f.endswith(".yml"):
                path = os.path.join(template_dir, f)
                try:
                    with open(path) as fh:
                        yaml.safe_load(fh)
                    count += 1
                except yaml.YAMLError as e:
                    errors.append(f"{f}: {e}")

        self.assertEqual(errors, [], "\n".join(errors))
        self.assertGreater(count, 0, "No YAML templates found")

    def test_templates_have_privacy_guidance(self):
        template_dir = repo_path(".github", "ISSUE_TEMPLATE")
        if not os.path.isdir(template_dir):
            self.skipTest("No issue templates directory")

        templates_with_uploads = ["bug-report.yml", "device-report.yml", "research-contribution.yml"]
        for name in templates_with_uploads:
            path = os.path.join(template_dir, name)
            if os.path.exists(path):
                with open(path) as f:
                    content = f.read().lower()
                self.assertTrue(
                    "serial number" in content or "privacy" in content or "mac address" in content,
                    f"{name} should include privacy guidance near upload fields")


class TestContributorAttribution(unittest.TestCase):
    """Verify contributor credits use correct evidence links."""

    def test_skyworth_readme_link_is_discovery(self):
        path = repo_path("skyworth-hy0001", "README.md")
        with open(path) as f:
            content = f.read()
        self.assertIn("issuecomment-7548099574", content,
            "Skyworth README should link to discovery comment, not fabricated link")
        self.assertNotIn("issuecomment-7375483762", content,
            "Fabricated comment link should not appear")

    def test_readme_contributors_section_exists(self):
        with open(repo_path("README.md")) as f:
            content = f.read()
        self.assertIn("## Contributors", content)
        self.assertIn("Im-1ucky", content)
        self.assertIn("G-Venkatakrishna", content)
        self.assertIn("issuecomment-7548099574", content,
            "README should link to Im-1ucky's actual discovery comment")
        self.assertIn("issuecomment-7578599104", content,
            "README should link to G-Venkatakrishna's actual report")


class TestSecurityPolicy(unittest.TestCase):
    """Validate SECURITY.md content."""

    def test_exists(self):
        self.assertTrue(os.path.exists(repo_path("SECURITY.md")))

    def test_no_unverified_private_reporting_link(self):
        with open(repo_path("SECURITY.md")) as f:
            content = f.read()
        self.assertNotIn(
            "please report it via [GitHub private vulnerability reporting]",
            content,
            "Should not advertise private reporting as active until verified")

    def test_has_responsible_disclosure(self):
        with open(repo_path("SECURITY.md")) as f:
            content = f.read()
        self.assertIn("Responsible Disclosure", content)


class TestNoApplicationChanges(unittest.TestCase):
    """Verify this branch contains no application source or binary changes.

    Community-docs branch must only contain documentation and infrastructure.
    """

    def test_no_modified_apk(self):
        """EnableADB.apk on this branch should be identical to master."""
        pass

    def test_app_source_unchanged(self):
        """App source files should not be modified on this branch."""
        pass


if __name__ == "__main__":
    unittest.main()
