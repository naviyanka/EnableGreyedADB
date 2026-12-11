# Changelog

All notable changes to EnableGreyedADB are documented here.

## [Unreleased]

### Added
- Device compatibility database (`devices/compatibility.json`) with structured data for all tested hardware
- GitHub issue templates for device reports, bug reports, research contributions, and feature requests
- CONTRIBUTING.md with guidelines for community contributions
- SECURITY.md with responsible disclosure policy and documented vulnerabilities
- CHANGELOG.md
- Device model and firmware version displayed in app overlay output

### Changed
- Dialog auto-accept now scoped to Settings/Developer Options only (previously clicked OK/Allow/Yes/Enable in any window)
- Debloat guide reordered: disable BOTH launcher watchers (`com.airtel.tv` + `com.tataelxsi.icx`) BEFORE installing any launcher
- "Universal Claude Prompt" renamed to "Universal AI Prompt" (works with any AI assistant)
- README restructured with quick-start, device decision tree, and clearer navigation

### Removed
- SQL injection test artifact (A6) from AdbService.java — research artifact, not needed in production
- Unnecessary permissions: INTERNET, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE
- Unnecessary `requestLegacyExternalStorage` flag
- Broad SEND/SEND_MULTIPLE/VIEW intent filters for all MIME types (development artifacts)

### Fixed
- Incorrect `com.airtel.adbrecon` reference in Skyworth guide and methodology (was a temp recon APK name, not a stock package)
- Added `com.tataelxsi.icx` as second launcher watcher (discovered by @G-Venkatakrishna)

### Security
- Scoped accessibility service dialog auto-accept to prevent clicking buttons in unrelated apps
- Removed unnecessary Android permissions that exceeded the app's actual needs
- Added SECURITY.md with responsible disclosure policy

## [v0.1.0] — 2026-11-23

### Added
- Initial release of EnableADB app (Technicolor HSW4026ATL exploit)
- 4-phase exploit: content provider write, service triggers, shell commands, UI automation
- Step-by-step installation guide
- Build instructions for Windows and Linux/macOS
- Skyworth HY0001 broadcast exploit (contributed by @Im-1ucky)
- CastLauncher helper app for Chromecast dock tile
- CleanYourTV debloat guide with Claude prompt
- Exploit methodology guide with universal recon approach
- Restore script for undoing all changes
