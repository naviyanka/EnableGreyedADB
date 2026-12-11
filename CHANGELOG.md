# Changelog

All notable changes to EnableGreyedADB are documented here.

This project has not had a formal tagged release yet. The sections below reflect the commit history.

## [Unreleased]

### Added
- Device compatibility database (`devices/compatibility.json`) with structured data for all tested hardware
- GitHub issue templates for device reports, bug reports, research contributions, and feature requests
- GitHub Actions CI: build validation, manifest checks, YAML/JSON validation, link checks
- CONTRIBUTING.md with guidelines for community contributions
- SECURITY.md with responsible disclosure policy and documented vulnerabilities
- CHANGELOG.md
- Device model and firmware version displayed in app overlay output
- Service lifecycle cleanup (overlay removal, callback cancellation on destroy)

### Changed
- Dialog auto-accept restricted to USB Debugging confirmation dialogs only, gated by `phase4Active` flag (5s-15s window)
- Accessibility config narrowed from `typeAllMask` to `typeWindowStateChanged`
- Toggle scan restricted to `tv.settings` package, removed broad "Debug" text matching
- Port 5555 diagnostic now reports "likely enabled" with caveats instead of asserting ADB is confirmed
- SecurityException from port check handled and reported honestly
- Debloat guide reordered: disable BOTH launcher watchers (`com.airtel.tv` + `com.tataelxsi.icx`) BEFORE installing any launcher
- "Universal Claude Prompt" renamed to "Universal AI Prompt" (works with any AI assistant)
- README restructured with quick-start, device decision tree, and clearer navigation
- MediaTek HY0001 reclassified from "mixed results" to "failed (1 report)" — only one test exists, and it failed

### Removed
- SQL injection test artifact (A6) from AdbService.java — research artifact, not needed in distributed app
- Unnecessary permissions: INTERNET, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE
- Unnecessary `requestLegacyExternalStorage` flag
- Broad SEND/SEND_MULTIPLE/VIEW intent filters for all MIME types (development artifacts)

### Fixed
- Incorrect `com.airtel.adbrecon` reference in Skyworth guide and methodology (was a temp recon APK name, not a stock package)
- Added `com.tataelxsi.icx` as second launcher watcher (discovered by @G-Venkatakrishna)
- Stale evidence URLs in device compatibility database

### Security
- Dialog auto-accept no longer clicks buttons in unrelated Settings screens or apps
- Accessibility service event processing fully disabled outside Phase 4 window
- Removed unnecessary Android permissions that exceeded the app's actual needs
- Parent chain clicking in toggle scan limited to immediate parent only
- Added SECURITY.md with responsible disclosure policy

## Initial Development — 2026-11-23

The following features were developed and committed but never formally released:

- EnableADB app (Technicolor HSW4026ATL exploit) — 4-phase approach: content provider write, service triggers, shell commands, UI automation
- Skyworth HY0001 broadcast exploit (contributed by @Im-1ucky)
- CastLauncher helper app for Chromecast dock tile
- Step-by-step installation guide
- Build instructions for Windows and Linux/macOS
- CleanYourTV debloat guide
- Exploit methodology guide with universal recon approach
- Restore script for undoing all changes
