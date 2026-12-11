"""Blocking checks on the packaged manifest and the diagnostic source surface."""

from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def android(name):
    return "{http://schemas.android.com/apk/res/android}" + name


manifest = ET.parse(sys.argv[1]).getroot()
require(manifest.get("package") == "com.debloat.adbdiagnostics", "Unexpected package")
require(manifest.get(android("versionCode")) == "1", "Unexpected version code")
require(manifest.get(android("versionName")) == "0.1.0-dev", "Unexpected version name")
sdk = manifest.find("uses-sdk")
require(sdk is not None, "Missing SDK information")
require(sdk.get(android("minSdkVersion")) == "21", "Unexpected minimum SDK")
require(sdk.get(android("targetSdkVersion")) == "34", "Unexpected target SDK")
permissions = [e.get(android("name")) for e in manifest if e.tag.startswith("uses-permission")]
require(permissions == ["android.permission.INTERNET"], f"Unexpected permissions: {permissions}")
app = manifest.find("application")
require(app is not None, "Missing application")
require(app.get(android("allowBackup")) == "false", "Backups must be disabled")
components = [e for e in app if e.tag in {"activity", "activity-alias", "provider", "receiver", "service"}]
require(len(components) == 1, "Exactly one component is expected")
activity = components[0]
require(activity.tag == "activity", "Unexpected component type")
require(activity.get(android("name")) in {".MainActivity", "com.debloat.adbdiagnostics.MainActivity"},
        "Unexpected activity")
require(activity.get(android("exported")) == "true", "Launcher activity must be exported")
actions = [e.get(android("name")) for e in activity.findall("intent-filter/action")]
require(actions == ["android.intent.action.MAIN"], f"Unexpected launcher actions: {actions}")

for source in Path(sys.argv[2]).rglob("*.java"):
    forbidden = re.search(
        r"\b(?:AccessibilityService|AccessibilityNodeInfo|performAction|dispatchGesture|"
        r"ProcessBuilder|sendBroadcast|startService|setComponentEnabledSetting|"
        r"getRootInActiveWindow|System\.getProperty|Log\.)\b"
        r"|Runtime\s*\.\s*getRuntime|content://|\.\s*(?:insert|update|delete|bulkInsert|applyBatch|putInt|putString)\s*\(",
        source.read_text(encoding="utf-8"),
    )
    require(not forbidden, f"{source.name} uses a forbidden surface: {forbidden.group() if forbidden else ''}")
print("Packaged manifest and diagnostic source guard passed")
