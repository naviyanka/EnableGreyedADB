# Technicolor (Vantiva) UIW4078ATL (Airtel Xstream IPTV, Android 14) — ADB Enable

**Confirmed by [@ArchaicScorer](https://github.com/ArchaicScorer)** on build `14.48.048-261126` — [components inventory and method](https://github.com/naviyanka/EnableGreyedADB/issues/1#issuecomment-7941859816)
**Confirmed by [@rickjoeantony](https://github.com/rickjoeantony)** on the older build `14.46.046-251113` — [device report](https://github.com/naviyanka/EnableGreyedADB/issues/15)
The same technique was also independently discovered by [@cheekupie-sh](https://github.com/cheekupie-sh) on the same day (Dec 22) for Android 14 UIW4078ATL / ASD-6101SR, and shared publicly — [xtreme-sidedoor](https://github.com/cheekupie-sh/xtreme-sidedoor) ([Wayback snapshot](https://web.archive.org/web/20261222124459/https://github.com/cheekupie-sh/xtreme-sidedoor))
**Suspended-box report by [@krishnasen2401](https://github.com/naviyanka/EnableGreyedADB/issues/33)** on build `14.31.040-250729`, with an Android 14 component-restore method

Enables ADB (and network ADB on port 5555) on the Vantiva UIW4078ATL Airtel Xstream IPTV box with **no root, no bootloader unlock, and no sideloaded APK**. The trigger is a single `am broadcast` run from an on-device terminal (Play Store Termux), using the box's own shell (`uid 2000` after you accept the on-TV prompt).

---

This guide records community reports on two firmware builds of one model. See the [device observations](../devices/) for the structured evidence and validation limits. Work only on a box you own or are authorised to test — the CPE is the operator's property.

## Device info

| Field | Value |
|-------|-------|
| Model | Technicolor (Vantiva) UIW4078ATL (`XstreamIPTV1_VT`) |
| Operator | Airtel Xstream (India), IPTV / OTT box |
| Android | 14 (SDK 34) |
| SoC | Amlogic (S905Y5 on the 14.46 report), 32-bit userspace |
| Builds reported | `14.48.048-261126`, `14.46.046-251113` |

---

## How it works

Unlike the HSW4026ATL (where an Accessibility Service writes the content provider directly), on the UIW4078ATL the ADB flag is driven by a system-UID service that listens for an OEM broadcast:

1. **`com.technicolor.enableServices`** (`android.uid.system`, holds `WRITE_SECURE_SETTINGS`) runs `EnableService`. On start it registers a dynamic `BroadcastReceiver` and, in `refreshDbRecord()`, calls `Settings.Global.putInt("adb_enabled", …)`.
2. The receiver listens for **`oem.intent.action.DEVELOPER_ENABLE`** (with `--ez toggle_value true`).
3. The flag is backed by **`com.technicolor.enableUpdates` → `EnableContentProvider`** at `content://com.technicolor.contentprovider/info/adb`, exported with **no permission**, stored in `/mnt/vendor/rsv/info.enable` (chmod 777 in `vendor/etc/init/init.tch.rc`).
4. `com.android.tv.settings/.system.development.DevelopmentActivity` is **exported with no permission**; opening it runs the ADB sync on this build because `ro.sys.enable.adb_via_settings=false`.

This is the same Technicolor provider stack as the HSW4026ATL, confirmed present on Android 14 Amlogic hardware. Full exported-components inventory: [@ArchaicScorer's writeup](https://github.com/naviyanka/EnableGreyedADB/issues/1#issuecomment-7941859816).

---

## Prerequisites

- **Termux** installed from the Play Store (open it via **Settings > Apps > See all apps > Google Play Store > Open**, then search for Termux).
- A way to bring Termux to the foreground on a locked/suspended box — e.g. a screenshot's **Share** target, or a launch shortcut in [TV Quick Actions](https://play.google.com/store/apps/details?id=dev.vodik7.tvquickactions.free). See [issue #1](https://github.com/naviyanka/EnableGreyedADB/issues/1) for what has worked for others.

---

## Method A — bare broadcast (confirmed on `14.48.048-261126`)

Run in Termux on the box:

```sh
am broadcast -W -a oem.intent.action.DEVELOPER_ENABLE \
  -p com.technicolor.enableServices --ez toggle_value true

getprop init.svc.adbd          # -> running
getprop service.adb.tcp.port   # -> 5555
```

One-time. Persists across reboots on the reported unit. It does **not** flip the greyed Developer-options toggle on screen, but `adbd` and network ADB come up.

## Method B — ordered sequence (required on the older `14.46.046-251113`)

On this older build the bare broadcast alone did **not** change state (`init.svc.adbd` stayed stopped). The `DEVELOPER_ENABLE` branch in `EnableService$1.onReceive` compares `getAction()` by reference, so a cold broadcast that arrives before the receiver context is warm misses the branch. Warm it first by starting the service and opening `DevelopmentActivity` (which runs `refreshDbRecord()` on this build), then broadcast:

```sh
PKG=com.technicolor.enableServices
SVC="$PKG/.EnableService"
DEV="com.android.tv.settings/.system.development.DevelopmentActivity"

am start-foreground-service -n "$SVC"
am startservice -n "$SVC"
am start -a android.settings.APPLICATION_DEVELOPMENT_SETTINGS -n "$DEV"
sleep 3
am broadcast -W -a oem.intent.action.DEVELOPER_ENABLE -p "$PKG" --ez toggle_value true
am startservice -n "$SVC"
sleep 2

getprop init.svc.adbd          # -> running
getprop service.adb.tcp.port   # -> 5555
```

Reproducer script (run inside Termux on the box): <https://gist.github.com/rickjoeantony/1f7a1499d38074776dd0fc9bb664140d>

---

## Connect from a PC

```sh
adb connect <box-ip>:5555
```

The TV shows **"Allow USB debugging?"** — accept it. You then get a shell:

```
<box-ip>:5555   device   model:XstreamIPTV1_VT   device:UIW4078ATL
$ adb shell id
uid=2000(shell) ... context=u:r:shell:s0
```

`adb install <apk>` then works directly. On these builds the "Install unknown apps" UI is hard-patched off (`SecurityFragment.needToShowManageResource()` and `isUnknownSourcesBlocked()` both `return true`), so no app-side unknown-sources grant is possible — but the ADB **shell install path bypasses it entirely**.

---

## After ADB is enabled

Disable the Airtel/Tata Elxsi middleware and OTA updaters so they can't revert your changes or re-block app launches (verify names with `pm list packages` first — the component set differs slightly from the HSW4026ATL):

```sh
adb shell pm disable-user --user 0 com.airtel.tv
adb shell pm disable-user --user 0 com.tataelxsi.icx
adb shell pm disable-user --user 0 com.airtel.fti
adb shell pm disable-user --user 0 com.firmware.update
adb shell pm disable-user --user 0 com.apps.updater
adb shell pm disable-user --user 0 com.android.companiondevicemanager
```

> **Order matters.** `com.tataelxsi.icx` and `com.airtel.tv` both watch `PACKAGE_ADDED` and disable the launcher/home activity of newly installed apps. Disable **both** before installing any third-party launcher. See [issue #2](https://github.com/naviyanka/EnableGreyedADB/issues/2) and the [CleanYourTV debloat guide](../CLEANYOURTV_GUIDE.md).

---

## Community walkthrough — suspended box, phone-only (no PC)

On a *suspended* UIW4078ATL the launcher blocks app launches, and you may not have a PC or a USB keyboard to hand. This end-to-end route, confirmed by the community on `14.46.046-251113`, needs only a phone. Credit to **[@krishnakushwa455-crypto](https://github.com/naviyanka/EnableGreyedADB/issues/15)** for the complete write-up, **[@Arnav-Sood03](https://github.com/naviyanka/EnableGreyedADB/issues/15)** for the Termux-open route and the repeated testing that pinned it down, and **[@rickjoeantony](https://github.com/naviyanka/EnableGreyedADB/issues/15)** for the underlying method and diagnostics.

**1. Pair your phone as a keyboard.** Install the **Google TV** app on your phone, tap **Connect TV**, pick your box, and enter the on-screen code (phone and box on the same Wi-Fi). You can now use the app's remote keyboard to type into the box — handy for pasting commands into Termux.

**2. Open Termux on the locked box.** Install **Projectivy Launcher**, enable its **Accessibility** setting, then **Configuration** → Projectivy **Settings** → **Export backup** → choose **Termux** → **Edit Directory** → type `cd` and Enter. Termux is now in the foreground. (See [issue #1](https://github.com/naviyanka/EnableGreyedADB/issues/1) for other ways in.)

**3. Enable ADB.** With the Google TV keyboard, run **Method A** (or **Method B** on `14.46`) from above in the box's Termux.

> **Enable Developer options first.** Reports of Method B "not working" on suspended boxes traced back to Developer options being **off**. Turn it on (Settings → About → press **Build** seven times) before running the sequence. The greyed USB-debugging toggle can stay greyed — `adbd` still comes up.

**4. Connect and debloat from the phone** (no PC needed). Install the **Remote ADB Shell** app on your phone, enter the box IP (Settings → About → Status, e.g. `192.168.1.100`), tap **Connect**, accept the on-TV prompt, then run the `pm disable-user` commands from the [After ADB is enabled](#after-adb-is-enabled) list in its terminal. Also disable **Android TV Core Services** from Settings → Apps → See all apps (no command needed).

**5. Make the launcher survive a reboot.** Without pressing Home, uninstall Projectivy from Settings, reinstall it from the Play Store, set it as the default launcher, and grant its permissions. Then in Projectivy **Settings → Power Options → Auto Start on Boot**, select **Projectivy Launcher**. Reinstall any apps you want so they show up in the launcher.

---

## Key differences from HSW4026ATL

| | Technicolor HSW4026ATL | Vantiva UIW4078ATL |
|---|---|---|
| Android | 11 (SDK 30) | 14 (SDK 34) |
| SoC | Broadcom | Amlogic |
| Trigger | Accessibility Service writes the provider + starts services | Single OEM broadcast (`oem.intent.action.DEVELOPER_ENABLE`) from shell/Termux |
| Sideload needed | Yes (EnableADB.apk) | No — broadcast only |
| `14.48` behaviour | — | Bare broadcast sufficient |
| `14.46` behaviour | — | Ordered sequence required (service + DevelopmentActivity first) |
| Unknown sources | Accessible | Hard-patched off; ADB shell install bypasses it |

---

> Security research / educational use only, on hardware you own or are authorised to test. The CPE is the operator's property. Do not use this to resell service or for any unlawful purpose.
