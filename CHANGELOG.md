# Changelog

## UIW4078ATL community findings (December 2026)

- Firmware `14.48.048-261126` identified via OTA image from otachecker.com (reported by @bharathraj0643).
- OTA firmware extraction confirmed Android 14 on Amlogic SoC with the same Technicolor/Vantiva content provider stack as HSW4026ATL: `com.technicolor.contentprovider`, `com.technicolor.android.cas.provider`, `com.technicolor.enableServices`, and unprotected `com.oem.provider`.
- @ArchaicScorer confirmed a working ADB enable method via broadcast to `com.technicolor.enableServices` — no APK sideloading required, persists across reboots.
- @ArchaicScorer documented the full exported components inventory including `com.technicolor.enableUpdates` hosting the unprotected content provider backed by `/mnt/vendor/rsv/info.enable`.
- Device database and documentation updated to reflect community-confirmed status.

## Community documentation

- Added a device evidence database and a human-readable compatibility table.
- Added contribution and disclosure guidance, issue forms, and blocking documentation checks.
- Clarified the scope of the existing research artifacts and corrected attribution and evidence links.

## Original research and community reports

- [@naviyanka](https://github.com/naviyanka/EnableGreyedADB/blob/54fe6cd0bc9cf68212f3a417375575015a69e184/EXPLOIT_METHODOLOGY.md) documented personal Technicolor HSW4026ATL research and published the historical project artifacts.
- [@G-Venkatakrishna](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7578599104) confirmed the historical result on the reported HSW4026ATL firmware and documented a distinct launcher restriction.
- [@Im-1ucky](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7548099574) documented an independent Skyworth HY0001 finding.
- [Further reports](devices/) recorded a failure on another HY0001 unit and installation and Settings restrictions on UIW4078ATL.
