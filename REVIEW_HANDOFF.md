# Review Handoff Document

Independent review of the `improvement/community-foundation` branch for the EnableGreyedADB project.

## Baseline

| Item | Value |
|------|-------|
| Master commit | `54fe6cd` |
| Feature branch HEAD | `2b177bd` |
| Commits ahead of master | 6 |
| Repository | `naviyanka/EnableGreyedADB` |
| Branch | `improvement/community-foundation` |

## Commit History (oldest first)

1. `71d1b2f` — Fix stale adbrecon reference in Skyworth methodology section
2. `e945efa` — Harden app: remove recon artifacts, scope auto-accept, strip permissions
3. `add14ea` — Add community infrastructure: templates, security policy, device database
4. `1d54d60` — Restructure README, rename universal prompt to AI-agnostic
5. `fc828cb` — Rebuild EnableADB.apk from hardened source
6. `2b177bd` — Tighten auto-accept to USB Debugging dialog only, add CI

## Change Summary

### Security-Sensitive Modifications (review priority)

**AdbService.java** — the core exploit app:

1. **Removed SQL injection test** (was research artifact "A6" that tested `'; DROP TABLE tch_info; --` against the content provider)

2. **Auto-accept dialog tightening** (most critical change):
   - Added `phase4Active` volatile boolean flag
   - `onAccessibilityEvent` handler now:
     - Returns immediately if `phase4Active` is false
     - Checks for "USB debugging" / "USB Debugging" text in the dialog before clicking any buttons
     - Only operates during the Phase 4 window (~5s to ~15s after service start)
   - `scanForToggle` dialog handler now:
     - Checks for "USB debugging" / "USB Debugging" / "Allow USB debugging" text before auto-clicking
     - Logs when no USB debugging dialog is found
   - **Previous behavior**: Auto-clicked OK/Allow/Yes/Enable on ANY dialog in ANY Settings window, ANY time the service was running
   - **New behavior**: Only auto-clicks when USB debugging text is present, only during Phase 4
   - **Remaining risk**: If another dialog happens to contain the text "USB debugging" during the ~10s Phase 4 window, it would be auto-accepted. This is extremely unlikely in practice but theoretically possible.

3. **Stripped permissions**: Removed INTERNET, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE (were development artifacts, not needed for the exploit)

4. **Removed intent filters**: SEND, SEND_MULTIPLE, VIEW for all MIME types (development artifacts)

5. **Added device fingerprint to overlay**: Build.MODEL, Build.MANUFACTURER, Build.DISPLAY, Build.VERSION.SDK_INT

### Documentation Changes

- **README.md**: Restructured with quick-start, device decision tree, badges, contributor credits table, cleaner navigation
- **EXPLOIT_METHODOLOGY.md**: "Universal Claude Prompt" renamed to "Universal AI Prompt", fixed stale `com.airtel.adbrecon` reference
- **SECURITY.md**: New — responsible disclosure policy, documented vulnerabilities
- **CONTRIBUTING.md**: New — contribution guidelines, safety rules, privacy guidelines
- **CHANGELOG.md**: New — full project change history
- **devices/compatibility.json**: New — structured device database (4 devices)
- **devices/README.md**: New — human-readable compatibility matrix

### CI/CD Changes

- **.github/workflows/validate.yml**: New — build validation, YAML checks, JSON validation, markdown link checking
- **.github/ISSUE_TEMPLATE/*.yml**: 4 new issue templates
- **.github/markdown-link-check.json**: Link checker config

## APK Audit

### EnableADB.apk (REBUILT in Phase 1)

| Field | Value |
|-------|-------|
| Filename | `app/EnableADB.apk` |
| Source module | `app/` |
| Application ID | `com.debloat.adbaccess` |
| Version name | `11.0` |
| Version code | `11` |
| File size | 20,952 bytes |
| SHA-256 | `4C4223F8C1C3ECF7B97B826A3BDE5F4E85B28673804503C5A5A7EEAB114E5AF6` |
| Signing cert SHA-256 | `0affaea57ac9a04b26d468ed497d86ce0aac59a053cd191b63b32cc9defeaf63` |
| Signing cert DN | `CN=debloat` |
| Same identity as previous | Yes — same keystore (`ks.jks`), same cert fingerprint |
| Upgrade-compatible | Yes — same signing identity, same package name, same version code |
| Rebuilt in Phase 1 | Yes — twice (commit fc828cb, then commit 2b177bd) |

### ADBTrigger.apk (NOT rebuilt)

| Field | Value |
|-------|-------|
| Filename | `skyworth-hy0001/ADBTrigger.apk` |
| Source module | `skyworth-hy0001/` |
| Application ID | `com.skyworth.adbtrigger` |
| Version name | not set in manifest |
| Version code | not set in manifest |
| File size | 8,586 bytes |
| SHA-256 | `71EF9FE55D4F7AA20FBD7F415A56A0DF6B83447773A1B0646AF377ABE5CC377C` |
| Signing cert SHA-256 | `0affaea57ac9a04b26d468ed497d86ce0aac59a053cd191b63b32cc9defeaf63` |
| Same identity as EnableADB | Yes |
| Rebuilt in Phase 1 | No — source unchanged, binary untouched |

### CastLauncher.apk (NOT rebuilt, NOT proposed for release)

| Field | Value |
|-------|-------|
| Filename | `castlauncher/CastLauncher.apk` |
| Source module | `castlauncher/` |
| Application ID | `com.debloat.castlauncher` |
| Version name | not set in manifest |
| Version code | not set in manifest |
| File size | 12,753 bytes |
| SHA-256 | `7E7DE545217C7ADF7B37C83291EC98BBF235B7265456E58CB768EAD044462E5E` |
| Signing cert SHA-256 | `0affaea57ac9a04b26d468ed497d86ce0aac59a053cd191b63b32cc9defeaf63` |
| Same identity as EnableADB | Yes |
| Rebuilt in Phase 1 | No |
| Notes | Helper utility for Chromecast dock tile, not part of the exploit. Present in repo but not proposed as a release asset. |

## Build Instructions

### EnableADB (Linux/CI)

```bash
SDK="$ANDROID_HOME"
BT="$SDK/build-tools/34.0.0"
AJ="$SDK/platforms/android-34/android.jar"

mkdir -p app/classes app/out

javac -source 8 -target 8 -bootclasspath "$AJ" \
  -d app/classes \
  app/src/com/debloat/adbaccess/AdbService.java \
  app/src/com/debloat/adbaccess/MainActivity.java

"$BT/d8" --min-api 21 --output app/out $(find app/classes -name "*.class")

"$BT/aapt2" compile --dir app/res -o app/compiled_res.zip

"$BT/aapt2" link -I "$AJ" --manifest app/AndroidManifest.xml \
  --min-sdk-version 21 --target-sdk-version 29 \
  -o app/app-unaligned.apk app/compiled_res.zip

jar uf app/app-unaligned.apk -C app/out classes.dex

"$BT/zipalign" -f 4 app/app-unaligned.apk app/app-aligned.apk

# Signing requires the project keystore (not included in repo)
"$BT/apksigner" sign --ks ks.jks --ks-pass pass:android \
  --key-pass pass:android --out app/EnableADB.apk app/app-aligned.apk
```

### Build Environment Used

- Windows 11 Pro 10.0.26300
- JDK 21 (temurin)
- Android SDK Build Tools 36.0.0
- Android platform android-37.0 (android.jar)
- Target SDK 29, Min SDK 21, Source/Target Java 8

## Test Commands

```bash
# Verify APK structure
aapt2 dump badging app/EnableADB.apk

# Verify signing
apksigner verify --print-certs app/EnableADB.apk

# Validate JSON
python3 -c "import json; json.load(open('devices/compatibility.json'))"

# Validate YAML templates
for f in .github/ISSUE_TEMPLATE/*.yml; do
  python3 -c "import yaml; yaml.safe_load(open('$f'))"
done

# Check for credential leaks
grep -ri "password\|secret\|token\|api_key\|private_key" \
  --include="*.md" --include="*.yml" --include="*.json" \
  --include="*.java" --include="*.xml" .
```

## Validation Results

| Check | Result |
|-------|--------|
| Java compilation | Pass (3 warnings: source/target 8 obsolescence, deprecated API) |
| DEX generation | Pass (4 desugaring warnings, cosmetic) |
| APK signing verification | Pass |
| JSON syntax (compatibility.json) | Pass |
| Credential scan | Pass — all matches are "do not share" warnings |
| Internal markdown links | Pass — all referenced files exist |
| Signing identity continuity | Pass — same cert as pre-Phase 1 APK |

## Known Limitations

1. **No unit tests exist.** This project is a hardware-dependent exploit tool. Unit testing the content provider write or accessibility service behavior requires either a real device or an emulator with Technicolor firmware (which doesn't exist in emulated form).

2. **No Android Lint run.** Would require a full Gradle project structure. The project uses a manual build pipeline (javac + d8 + aapt2). Adding Lint would require either migrating to Gradle or running standalone lint — not done in Phase 1.

3. **No static security analysis tool run.** Tools like MobSF or spotbugs would need additional setup. The manual code review in this document covers the security-critical paths.

4. **Build is not fully reproducible.** The committed APK was signed with the project keystore. CI builds will verify compilation but cannot produce a byte-identical APK without the same keystore.

5. **ADBTrigger.apk not rebuilt.** Its source was not modified in Phase 1. The binary in the repo was built in a prior session. CI workflow validates that it compiles from source.

## Pending Hardware Tests

No physical hardware testing was performed in Phase 1. The following need testing:

1. **EnableADB.apk on Technicolor HSW4026ATL**: Verify the tightened auto-accept still confirms the USB Debugging dialog. Risk: if the dialog text doesn't contain "USB debugging" (case-sensitive check covers both "USB debugging" and "USB Debugging"), the auto-accept won't fire and Phase 4 will be less effective. Phases 1-3 (content provider, services, shell) are unchanged and unaffected.

2. **ADBTrigger.apk on Skyworth HY0001 MStar**: No changes to this APK, but no maintainer has this hardware.

## Decisions Requiring Maintainer Approval

1. **Push branch to remote** — authorized, proceeding after this document
2. **Create draft PR** — authorized, proceeding after this document
3. **Merge PR to master** — not yet authorized
4. **Publish release** — not yet authorized
5. **Release version number** — recommendation: `v0.11.0-beta` (see section below)
6. **Update repo description/topics** — not yet authorized
7. **Close issues** — not authorized
8. **CastLauncher inclusion in release** — currently excluded; maintainer to decide

## Version Recommendation

**Recommended: `v0.11.0-beta`**

Rationale:
- The app manifest says version 11 (`versionCode="11"`, `versionName="11.0"`), reflecting 11 development iterations
- v1.0.0 implies stability and completeness; this project has community-reproduced exploits but no formal testing infrastructure
- The hardened auto-accept has not been tested on physical hardware
- A beta tag signals "works but verify on your hardware"
- Once hardware testing confirms the Phase 1 changes work correctly, promote to `v0.11.0` or `v1.0.0`

## Recommended Repository Settings (for maintainer to apply)

**Description:**
```
Enable greyed-out USB Debugging on operator-locked Android TV set-top boxes — no root, no bootloader unlock
```

**Topics:**
```
android-tv adb usb-debugging set-top-box airtel technicolor skyworth accessibility-service reverse-engineering debloat
```
