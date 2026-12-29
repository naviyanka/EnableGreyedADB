# Changelog

## Community guidelines, agent notes, and a "Read first" hub (December 2026)

- Added a short [Code of Conduct](CODE_OF_CONDUCT.md) (be kind, stay on topic, own-hardware only) and a written [credit policy](CREDITS.md) — we credit generously, credit independent work, and don't rank who was "first" or remove anyone's name. Linked both from the README.
- Added [AGENTS.md](AGENTS.md) and expanded [`docs/llms.txt`](docs/llms.txt) so an AI assistant pointed at the repo answers from the docs (matching exact model and firmware), keeps scope to own-hardware research, and helps the person open a device report when their configuration isn't covered.
- Created a pinned **"Read first — common setup blockers"** issue (signal lock after reset, opening apps on a suspended box, developer options) so recurring questions have one place to land, and surfaced it with a callout at the top of the README.
- Added a signal-lock recovery entry to the website FAQ (pointing to the GitHub recovery notes; the site still does not reproduce step-by-step procedures).

## ARRIS VIP7220SIAI solved, and a Community section (December 2026)

- Moved the ARRIS Xstream4_AR (`VIP7220SIAI`, Android 12, Amlogic) from *unsupported* to a **community discovery** (#20). A public writeup by @xpjain documented a working, no-root, reboot-persistent enable on this box and credited this repo. It uses the same exported, permission-less `oem.intent.action.DEVELOPER_ENABLE` broadcast as the UIW4078ATL, here hosted by `com.arris.icxcontentprovider` — confirming the Technicolor, Vantiva, and ARRIS boxes share one enable mechanism. Original diagnostics by @murugan778.
- Added a **Community** section to the README crediting everyone who has contributed, tested, or reported — contributors, helpers, and issue reporters alike.

## Factory reset and signal-lock recovery (December 2026)

- Documented the "no dish" setup trap: a factory reset keeps ADB enabled (the flag lives in the vendor reserve partition and survives the wipe), but the box returns to first-boot setup and stalls at "Signal Lock Unsuccessful" when no dish is attached. Added the bypass — hold the bottom-right remote key next to `0` at that screen until the right-side settings panel opens — to the [CleanYourTV guide](CLEANYOURTV_GUIDE.md) and the [Skyworth notes](skyworth-hy0001/). Reported by @rahul87878 (#19); reset-persistence confirmed by @Arnav-Sood03 and @krishnakushwa455-crypto (#15).
- Added the safe launcher-swap order (install and default a new launcher before disabling the stock Airtel launcher, to avoid a blank Home) to the CleanYourTV guide.

## UIW4078ATL phone-only walkthrough (December 2026)

- Added a community-confirmed, phone-only end-to-end walkthrough to the [`uiw4078atl/`](uiw4078atl/) guide for suspended boxes: pairing a phone as a keyboard via the Google TV app, opening Termux through Projectivy's export-backup route, enabling Developer options before the sequence, debloating from the phone via the Remote ADB Shell app (no PC), and setting Projectivy to auto-start on boot. Credit to @krishnakushwa455-crypto (complete write-up), @Arnav-Sood03 (Termux-open route and testing), and @rickjoeantony (method and diagnostics), confirmed on #15.
- Noted that the earlier Method B failures on a suspended unit traced to Developer options being off, not the method or firmware.
- Added `com.android.companiondevicemanager` to the post-ADB debloat list.

## New device reports and corrections (December 2026)

- Added the ARRIS Xstream4_AR (`VIP7220SIAI`, Android 12, firmware `12.24.00.4.1`, Amlogic) as an unsupported configuration, tracked under #20 (reported by @murugan778). No validated enablement path is known; an unprivileged app hits Binder/SecurityException restrictions, the same class as the Android 14 UIW box.
- Documented that the enablement app's `port 5555=closed` line is a false negative on the HSW4026ATL: once `adb_enabled=1`, the box listens on TCP 5555 and `adb connect <ip>:5555` + accepting the on-screen prompt connects without root (verified by @DARKLORD1290, #17).

## UIW4078ATL community findings (December 2026)

- Firmware `14.48.048-261126` identified via OTA image from otachecker.com (reported by @bharathraj0643).
- OTA firmware extraction confirmed Android 14 on Amlogic SoC with the same Technicolor/Vantiva content provider stack as HSW4026ATL: `com.technicolor.contentprovider`, `com.technicolor.android.cas.provider`, `com.technicolor.enableServices`, and unprotected `com.oem.provider`.
- @ArchaicScorer confirmed a working ADB enable method via broadcast to `com.technicolor.enableServices` — no APK sideloading required, persists across reboots.
- @ArchaicScorer documented the full exported components inventory including `com.technicolor.enableUpdates` hosting the unprotected content provider backed by `/mnt/vendor/rsv/info.enable`.
- @rickjoeantony confirmed the method from Termux on the box (no root, no sideload) on the older build `14.46.046-251113`, where the bare broadcast alone did not take and an ordered sequence (start `EnableService`, open `DevelopmentActivity`, then broadcast) was required. Reproducer gist: https://gist.github.com/rickjoeantony/1f7a1499d38074776dd0fc9bb664140d
- Added [`uiw4078atl/`](uiw4078atl/) with the step-by-step Termux broadcast method for both builds (bare broadcast for `14.48.048-261126`, ordered sequence for `14.46.046-251113`), connection and post-ADB debloat steps.
- Device database and documentation updated to reflect community-confirmed status on both UIW4078ATL builds.

## Community documentation

- Added a device evidence database and a human-readable compatibility table.
- Added contribution and disclosure guidance, issue forms, and blocking documentation checks.
- Clarified the scope of the existing research artifacts and corrected attribution and evidence links.

## Original research and community reports

- [@naviyanka](https://github.com/naviyanka/EnableGreyedADB/blob/54fe6cd0bc9cf68212f3a417375575015a69e184/EXPLOIT_METHODOLOGY.md) documented personal Technicolor HSW4026ATL research and published the historical project artifacts.
- [@G-Venkatakrishna](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7578599104) confirmed the historical result on the reported HSW4026ATL firmware and documented a distinct launcher restriction.
- [@Im-1ucky](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7548099574) documented an independent Skyworth HY0001 finding.
- [Further reports](devices/) recorded a failure on another HY0001 unit and installation and Settings restrictions on UIW4078ATL.
