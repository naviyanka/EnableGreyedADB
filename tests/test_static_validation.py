"""
Static validation tests for EnableGreyedADB.
Runs without Android hardware or emulator.
Tests manifest correctness, permission safety, database integrity,
documentation links, and source code safety properties.

Usage: python -I tests/test_static_validation.py
"""
import json
import os
import sys
import unittest
import xml.etree.ElementTree as ET

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestEnableADBManifest(unittest.TestCase):
    """Verify EnableADB app manifest declares expected and only expected components."""

    def setUp(self):
        path = os.path.join(REPO_ROOT, "app", "AndroidManifest.xml")
        self.tree = ET.parse(path)
        self.root = self.tree.getroot()
        self.ns = {"android": "http://schemas.android.com/apk/res/android"}

    def test_package_name(self):
        self.assertEqual(self.root.get("package"), "com.debloat.adbaccess")

    def test_version_code(self):
        vc = self.root.get("{http://schemas.android.com/apk/res/android}versionCode")
        self.assertEqual(vc, "11")

    def test_version_name(self):
        vn = self.root.get("{http://schemas.android.com/apk/res/android}versionName")
        self.assertEqual(vn, "11.0")

    def test_no_internet_permission(self):
        perms = [p.get("{http://schemas.android.com/apk/res/android}name")
                 for p in self.root.findall("uses-permission")]
        self.assertNotIn("android.permission.INTERNET", perms,
                         "INTERNET permission must not be declared")

    def test_no_external_storage_permission(self):
        perms = [p.get("{http://schemas.android.com/apk/res/android}name")
                 for p in self.root.findall("uses-permission")]
        self.assertNotIn("android.permission.WRITE_EXTERNAL_STORAGE", perms)
        self.assertNotIn("android.permission.READ_EXTERNAL_STORAGE", perms)

    def test_expected_permissions_present(self):
        perms = [p.get("{http://schemas.android.com/apk/res/android}name")
                 for p in self.root.findall("uses-permission")]
        self.assertIn("android.permission.WRITE_SETTINGS", perms)
        self.assertIn("android.permission.WRITE_SECURE_SETTINGS", perms)

    def test_permission_count(self):
        perms = self.root.findall("uses-permission")
        self.assertEqual(len(perms), 2,
                         f"Expected exactly 2 permissions, got {len(perms)}")

    def test_exported_components(self):
        app = self.root.find("application")
        exported = []
        for child in app:
            exp = child.get("{http://schemas.android.com/apk/res/android}exported")
            name = child.get("{http://schemas.android.com/apk/res/android}name")
            if exp == "true":
                exported.append(name)
        self.assertEqual(set(exported), {".MainActivity", ".AdbService"},
                         f"Unexpected exported components: {exported}")

    def test_no_request_legacy_external_storage(self):
        app = self.root.find("application")
        val = app.get("{http://schemas.android.com/apk/res/android}requestLegacyExternalStorage")
        self.assertIsNone(val, "requestLegacyExternalStorage must not be set")

    def test_no_broad_intent_filters(self):
        """No SEND/SEND_MULTIPLE/VIEW intent filters should exist."""
        app = self.root.find("application")
        for activity in app.findall("activity"):
            for intent_filter in activity.findall("intent-filter"):
                for action in intent_filter.findall("action"):
                    name = action.get("{http://schemas.android.com/apk/res/android}name")
                    self.assertNotIn("SEND", name or "",
                                     f"Broad intent filter found: {name}")
                    if name == "android.intent.action.VIEW":
                        self.fail("VIEW intent filter should not exist")


class TestADBTriggerManifest(unittest.TestCase):
    """Verify ADBTrigger manifest."""

    def setUp(self):
        path = os.path.join(REPO_ROOT, "skyworth-hy0001", "AndroidManifest.xml")
        self.tree = ET.parse(path)
        self.root = self.tree.getroot()

    def test_package_name(self):
        self.assertEqual(self.root.get("package"), "com.skyworth.adbtrigger")

    def test_has_broadcast_permission(self):
        perms = [p.get("{http://schemas.android.com/apk/res/android}name")
                 for p in self.root.findall("uses-permission")]
        self.assertIn("com.skyworth.sysctl.permission.broadcast", perms)

    def test_permission_count(self):
        perms = self.root.findall("uses-permission")
        self.assertEqual(len(perms), 1)


class TestAccessibilityConfig(unittest.TestCase):
    """Verify accessibility service configuration is appropriately scoped."""

    def setUp(self):
        path = os.path.join(REPO_ROOT, "app", "res", "xml", "accessibility_config.xml")
        self.tree = ET.parse(path)
        self.root = self.tree.getroot()
        self.ns = "http://schemas.android.com/apk/res/android"

    def test_event_types_not_all(self):
        types = self.root.get(f"{{{self.ns}}}accessibilityEventTypes")
        self.assertNotEqual(types, "typeAllMask",
                            "Accessibility config must not use typeAllMask")

    def test_event_types_window_only(self):
        types = self.root.get(f"{{{self.ns}}}accessibilityEventTypes")
        self.assertEqual(types, "typeWindowStateChanged")

    def test_can_retrieve_window_content(self):
        val = self.root.get(f"{{{self.ns}}}canRetrieveWindowContent")
        self.assertEqual(val, "true")


class TestSourceCodeSafety(unittest.TestCase):
    """Static checks on AdbService.java source code."""

    def setUp(self):
        path = os.path.join(REPO_ROOT, "app", "src", "com", "debloat",
                            "adbaccess", "AdbService.java")
        with open(path, "r") as f:
            self.source = f.read()

    def test_phase4_active_flag_exists(self):
        self.assertIn("phase4Active", self.source)

    def test_service_running_flag_exists(self):
        self.assertIn("serviceRunning", self.source)

    def test_on_destroy_cleanup(self):
        self.assertIn("onDestroy", self.source)
        self.assertIn("removeCallbacksAndMessages", self.source)

    def test_no_sql_injection_test(self):
        self.assertNotIn("DROP TABLE", self.source)
        self.assertNotIn("'; DROP", self.source)

    def test_no_internet_socket_without_security_handling(self):
        """Port check must handle SecurityException."""
        self.assertIn("SecurityException", self.source)

    def test_phase4_gates_event_handler(self):
        """onAccessibilityEvent must check phase4Active before processing."""
        idx = self.source.index("onAccessibilityEvent")
        snippet = self.source[idx:idx+200]
        self.assertIn("phase4Active", snippet)

    def test_usb_debugging_text_check_in_event_handler(self):
        """Event handler must verify USB debugging text before clicking."""
        idx = self.source.index("onAccessibilityEvent")
        handler_code = self.source[idx:idx+800]
        self.assertIn("USB debugging", handler_code)

    def test_scan_for_toggle_checks_package(self):
        """scanForToggle must verify it's in tv.settings."""
        idx = self.source.index("private void scanForToggle")
        snippet = self.source[idx:idx+600]
        self.assertIn("tv.settings", snippet)

    def test_no_broad_debug_text_match(self):
        """Should not match just 'Debug' or 'debugging' (too broad)."""
        idx = self.source.index("scanForToggle")
        scan_code = self.source[idx:idx+600]
        lines = scan_code.split("\n")
        text_array_lines = [l for l in lines if "String[] texts" in l or "String[]texts" in l]
        for line in text_array_lines:
            self.assertNotIn('"debugging"', line,
                             "Bare 'debugging' match is too broad")
            self.assertNotIn('"Debug"', line,
                             "Bare 'Debug' match is too broad")


class TestDeviceDatabase(unittest.TestCase):
    """Validate device compatibility database structure and content."""

    def setUp(self):
        path = os.path.join(REPO_ROOT, "devices", "compatibility.json")
        with open(path) as f:
            self.db = json.load(f)
        self.devices = self.db["devices"]

    def test_has_devices(self):
        self.assertGreater(len(self.devices), 0)

    def test_required_fields(self):
        required = ["id", "manufacturer", "model", "operator",
                     "android_version", "verification_level", "contributors"]
        for d in self.devices:
            for field in required:
                self.assertIn(field, d, f"Missing '{field}' in device {d.get('id', '?')}")

    def test_contributor_evidence_links(self):
        for d in self.devices:
            for c in d["contributors"]:
                self.assertIn("github", c)
                self.assertIn("evidence", c)
                ev = c["evidence"]
                self.assertTrue(ev.startswith("https://github.com/"),
                                f"Evidence not GitHub URL: {ev} for {c['github']}")

    def test_valid_verification_levels(self):
        valid = set(self.db["verification_levels"].keys())
        for d in self.devices:
            self.assertIn(d["verification_level"], valid,
                          f"Invalid verification_level '{d['verification_level']}' for {d['id']}")

    def test_no_mixed_results_without_evidence(self):
        """mixed_results requires evidence of both success and failure."""
        for d in self.devices:
            if d["verification_level"] == "mixed_results":
                self.fail(f"Device {d['id']} uses 'mixed_results' — "
                          "this requires evidence of both success and failure "
                          "on the same hardware variant")

    def test_unique_ids(self):
        ids = [d["id"] for d in self.devices]
        self.assertEqual(len(ids), len(set(ids)), "Duplicate device IDs")

    def test_mediatek_not_mixed(self):
        """MediaTek HY0001 should not be classified as mixed_results."""
        for d in self.devices:
            if d["id"] == "skyworth-hy0001-mediatek":
                self.assertNotEqual(d["verification_level"], "mixed_results")


class TestDocumentationLinks(unittest.TestCase):
    """Verify that files referenced from README and other docs exist."""

    EXPECTED_FILES = [
        "LICENSE",
        "SECURITY.md",
        "CHANGELOG.md",
        "EXPLOIT_METHODOLOGY.md",
        "CLEANYOURTV_GUIDE.md",
        ".github/CONTRIBUTING.md",
        "devices/compatibility.json",
        "devices/README.md",
        "skyworth-hy0001/README.md",
        "app/EnableADB.apk",
        "app/AndroidManifest.xml",
        "skyworth-hy0001/AndroidManifest.xml",
        ".github/ISSUE_TEMPLATE/device-report.yml",
        ".github/ISSUE_TEMPLATE/bug-report.yml",
        ".github/ISSUE_TEMPLATE/research-contribution.yml",
        ".github/ISSUE_TEMPLATE/feature-request.yml",
    ]

    def test_all_referenced_files_exist(self):
        missing = []
        for f in self.EXPECTED_FILES:
            path = os.path.join(REPO_ROOT, f)
            if not os.path.exists(path):
                missing.append(f)
        self.assertEqual(missing, [], f"Missing files: {missing}")


class TestIssueTemplates(unittest.TestCase):
    """Validate issue template YAML files."""

    def test_yaml_syntax(self):
        import importlib
        try:
            yaml = importlib.import_module("yaml")
        except ImportError:
            self.skipTest("PyYAML not installed")
        template_dir = os.path.join(REPO_ROOT, ".github", "ISSUE_TEMPLATE")
        for fname in os.listdir(template_dir):
            if fname.endswith(".yml"):
                path = os.path.join(template_dir, fname)
                with open(path) as f:
                    try:
                        data = yaml.safe_load(f)
                        self.assertIsNotNone(data, f"Empty template: {fname}")
                        self.assertIn("name", data, f"Missing 'name' in {fname}")
                    except yaml.YAMLError as e:
                        self.fail(f"YAML parse error in {fname}: {e}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
