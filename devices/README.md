# Device observations

These records describe historical findings and individual reports. Each result applies to the configuration and evidence listed. All entries mark current application revisions as unvalidated. A model name can cover multiple hardware variants.

| Device | Android | Firmware | Evidence status |
| --- | --- | --- | --- |
| Technicolor HSW4026ATL | 11 | 5.0.2803-240304 | Historical reproduction |
| Skyworth HY0001 (reported MStar) | 10 | Unknown | Community discovery |
| Skyworth HY0001 (inferred MediaTek) | 10 | Unknown | Reported failure |
| Technicolor (Vantiva) UIW4078ATL | 14 | 14.48.048-261126 | Community discovery |
| Technicolor (Vantiva) UIW4078ATL | 14 | 14.46.046-251113 | Community discovery |
| ARRIS Xstream4_AR (VIP7220SIAI) | 12 | 12.24.00.4.1 | Community discovery |
| Skyworth HY0001 (MT5221) | 10 | C10.5.0-20250818 | Community discovery |
| Sercomm XstreamIPTV2-SM | 14 | 14.01.041 | Unsupported configuration |

## Technicolor HSW4026ATL

Historical reproduction on the exact reported firmware. The separate launcher restriction was also documented. The report does not identify the APK by checksum. Exact model and firmware reported by the contributor.

- [@naviyanka — Original Technicolor research and project author](https://github.com/naviyanka/EnableGreyedADB/blob/54fe6cd0bc9cf68212f3a417375575015a69e184/EXPLOIT_METHODOLOGY.md)
- [@G-Venkatakrishna — Historical reproduction and firmware identification](https://github.com/naviyanka/EnableGreyedADB/issues/2)
- [@G-Venkatakrishna — Independent launcher watcher discovery](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7578599104)

## Skyworth HY0001 (reported MStar)

The Technicolor app failed on this unit. The same contributor later reported a separate Skyworth finding and a result that survived reboot. The packaged companion APK has no independent validation in this record. MStar identification reported by the contributor.

- [@Im-1ucky — Original failed Technicolor-app test and reported MStar identification](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7437144902)
- [@Im-1ucky — Independent Skyworth discovery and reported result](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7548099574)

## Skyworth HY0001 (inferred MediaTek)

One reporter observed a refused connection after trying ADBTrigger. Applies to the reported unit only. MediaTek inferred from package names in one report. Chipset not independently verified.

- [@pankajsharmamp — Single-unit failure report and package evidence](https://github.com/naviyanka/EnableGreyedADB/issues/3)

## Technicolor (Vantiva) UIW4078ATL

Community-confirmed ADB enable on Android 14 Amlogic hardware via broadcast to `com.technicolor.enableServices`. OTA firmware analysis independently confirmed the same Technicolor content provider infrastructure as the HSW4026ATL (`com.technicolor.contentprovider`, `com.technicolor.android.cas.provider`, unprotected `com.oem.provider`). The method requires no APK sideloading. Firmware `14.48.048-261126` confirmed via OTA image extraction. Vantiva is the rebranded Technicolor.

- [@TechMorgan — Original model and installation restriction report](https://github.com/naviyanka/EnableGreyedADB/issues/1)
- [@bharathraj0643 — OTA update checker link and additional observation](https://github.com/naviyanka/EnableGreyedADB/issues/1#issuecomment-7921103250)
- [@naviyanka — OTA firmware extraction and partition analysis confirming Technicolor provider stack](https://github.com/naviyanka/EnableGreyedADB/issues/1#issuecomment-7923573913)
- [@ArchaicScorer — Confirmed working ADB enable method and full exported components inventory](https://github.com/naviyanka/EnableGreyedADB/issues/1#issuecomment-7953831547)

## Technicolor (Vantiva) UIW4078ATL (build 14.46.046-251113)

Community-confirmed ADB enable from Termux on the box with no root and no sideloaded APK, on an older build than the 14.48.048-261126 report. On this build the bare `oem.intent.action.DEVELOPER_ENABLE` broadcast alone did not take; an ordered sequence — start `com.technicolor.enableServices/.EnableService`, open the exported `DevelopmentActivity`, then send the broadcast — was required. Reboot-persistent on the reported unit. Same Technicolor `enableServices` and content provider stack as 14.48.048-261126. Amlogic S905Y5, 32-bit userspace. The step-by-step method is in the [UIW4078ATL guide](../uiw4078atl/).

- [@rickjoeantony — Confirmed ADB enable from Termux via ordered broadcast sequence on build 14.46.046-251113](https://github.com/naviyanka/EnableGreyedADB/issues/15)

## ARRIS Xstream4_AR (VIP7220SIAI)

Community discovery on a new ARRIS/Amlogic platform (Android 12, build `12.24.00.4.1`), confirmed outside this repository and credited to it. The box was first reported here with Developer Options enabled but USB debugging greyed out, no Wireless debugging, `adbd` stopped, and a locked `user` build (`ro.debuggable=0`, `ro.secure=1`, `ro.adb.secure=1`) — the same class of restriction as the Android 14 UIW box. A public writeup later documented a working, reboot-persistent, no-root enable on the same model: the ADB switch is the same exported, permission-less `oem.intent.action.DEVELOPER_ENABLE` broadcast (extra `toggle_value`) used on the UIW4078ATL, here hosted by the system-uid app `com.arris.icxcontentprovider`. It runs the OEM `enableADB()` routine (the operator's TR-069 `EnableADB` call), setting `adb_enabled=1`, writing a persistent vendor flag, and flipping `persist.sys.usb.config=adb`, after which `adbd` listens on TCP 5555. The suspended-box kiosk (`com.airtel.tv` `checkSubscriptionAndLaunchTVCode6`) and the TR-069 re-lock client (`com.tataelxsi.icx`) are cleared with reversible `pm disable-user`. This confirms the Technicolor, Vantiva, and ARRIS boxes share one enable mechanism.

- [@murugan778 — Model, firmware, build fingerprint, and read-only diagnostics on the ARRIS VIP7220SIAI](https://github.com/naviyanka/EnableGreyedADB/issues/20)
- [@xpjain — Independent no-root ADB enable via the `oem.intent.action.DEVELOPER_ENABLE` receiver in `com.arris.icxcontentprovider`, reported via Reddit and credited to this repo](https://github.com/naviyanka/EnableGreyedADB/issues/20#issuecomment-8103220114)

## Skyworth HY0001 (MT5221, build C10.5.0-20250818)

Community-confirmed no-root ADB enable on a newer HY0001 build than the earlier Skyworth reports. On this firmware the stock action-only `ENABLE_ADB` broadcast does **not** take: `SysCtlBroadcastReceiver` reads `intent.getStringExtra("status")` and returns early when it is absent. A helper that declares `com.skyworth.sysctl.permission.broadcast` and sends the **string** extra `status="true"` to the explicit component `com.skyworth.sysctl.provider/.SysCtlBroadcastReceiver` enabled persistent Wi-Fi ADB (real `uid=2000` shell, port 5555). On this build the receiver is both manifest-declared and dynamically registered on boot. ADB survived reboot and survived uninstalling the trigger, but only with the Airtel middleware and OTA packages disabled; persistence on untouched stock is not established. The OEM `SysCtlProvider.apk` was not redistributed (SHA-256 recorded in the report). The [trigger source](../skyworth-hy0001/) now sends the required extra; the committed APK predates it. MediaTek MT5221, `XStream-Smart-Box-002`, security patch 2025-07-01.

- [@dhanuhammer — Confirmed no-root ADB enable via the string extra `status="true"` to the explicit `SysCtlBroadcastReceiver` on build C10.5.0-20250818](https://github.com/naviyanka/EnableGreyedADB/issues/40)
- [@schandrasv — Earlier diagnostic report on the same build (broadcast sent but `adbd` stopped, with property and permission dumps)](https://github.com/naviyanka/EnableGreyedADB/issues/35)

## Sercomm XstreamIPTV2-SM (Realtek RTD1325)

Unsupported configuration. Developer options is reachable (tap Build number seven times), but USB and Wireless debugging are greyed out. Unlike the Technicolor/Vantiva/ARRIS (Amlogic) and Skyworth (MediaTek) boxes, the restriction here is enforced by Android 14's official **Device Financing Lock** (`com.android.devicelockcontroller` APEX module, declaring `MANAGE_DEVICE_POLICY_DEBUGGING_FEATURES`), not a vendor broadcast receiver. Its `DeviceLockSettingsActivity` shows a genuine "Financed device info" system screen restricting developer options until the device is paid off. Every plausible OEM package (`com.airtel.fti`, `com.oem.provider`, `com.oem.firmware`, `com.sercomm.receiver`, `com.firmware.update`, `com.rtk.partnerconfig`, `com.rtk.partnerinterface`) was manifest-inspected and none exposes a debug-enable action; the lock controller's own release activities are `exported="false"` and reject third-party starts. No unprivileged-app bypass was found, and no public root is known for the RTD1325. Researcher notes for this chipset: Termux's `pm` shim is broken (use `cmd package list packages --user 0`), `cmd package dump` needs the `DUMP` permission (use `aapt dump xmltree` instead), and `cmd`/`pm` queries need an explicit `--user 0` to avoid an `INTERACT_ACROSS_USERS` failure. Build fingerprint `Airtel-Xstream/XstreamIPTV2_SM/ASD6101SR:14/UTT1.241206.001/14.01.041:user/release-keys`, codename ASD-6101SR.

- [@shahae7 — Root-cause analysis identifying the Android 14 Device Financing Lock and confirming no unprivileged bypass after full package-manifest inspection](https://github.com/naviyanka/EnableGreyedADB/issues/41)
- [@shahae7 — Structured device report for the same unit and finding](https://github.com/naviyanka/EnableGreyedADB/issues/42)

The [JSON database](compatibility.json) records the structured data. Update both files when the evidence changes. CI checks the table against JSON. Submit new observations using the [device report form](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=device-report.yml). A failed or incomplete observation is useful when it includes the exact model and any known firmware or artifact revision.
