# Changelog

All notable changes to this project will be documented in this file.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Device compatibility database (`devices/compatibility.json`) with verified evidence links
- Community infrastructure: issue templates, CONTRIBUTING.md, SECURITY.md
- GitHub Actions CI for documentation and data validation
- Skyworth HY0001 guide and ADBTrigger.apk (contributed by [@Im-1ucky](https://github.com/Im-1ucky))
- Exploit methodology guide documenting the full 11-version discovery process

### Changed
- README restructured with device compatibility table and contributor credits
- Corrected Skyworth discovery link to actual comment (#issuecomment-7548099574)
- UIW4078ATL status changed from "unsupported" to "untested" (no exploit has been attempted)
- MediaTek HY0001 chipset identification clarified as inferred from package names

### Fixed
- Fabricated evidence URL in Skyworth README corrected to verified comment link

## Initial Development — 2026-11-23

Initial commit of the EnableGreyedADB project:
- EnableADB.apk (Technicolor HSW4026ATL content provider exploit)
- Step-by-step guide for enabling ADB on greyed-out Airtel Xstream Smart Box
- Exploit methodology guide (11-version discovery journey)
- Build instructions for Windows and Linux/macOS
- CleanYourTV debloat guide
- MIT license

This was the initial public release. No version tags were created.
