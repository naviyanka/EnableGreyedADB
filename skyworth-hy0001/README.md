# Skyworth HY0001 (Airtel Xstream Box, Android 10) — ADB Enable

**Discovered by [@Im-1ucky](https://github.com/Im-1ucky)** — [original writeup](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7548099574)

Enables persistent Wi-Fi ADB (port 5555) on the Skyworth HY0001 variant of the Airtel Xstream Box without root, bootloader unlock, or USB cable.

---

This guide records a historical report on one HY0001 variant. See the [device observations](../devices/) for separate results and validation limits.

## Device Info

| Field | Value |
|-------|-------|
| Model (`ro.product.model`) | Skyworth HY0001 (`XStream-Smart-Box-002`) |
| Operator | Airtel Xstream |
| Android (`ro.build.version.release`) | 10 |
| Board Platform (`ro.board.platform`) | MediaTek (`mt5221`) |
| Firmware / Display ID (`ro.build.display.id`) | `QTG1.200217.001 C9.5.0-20240531` |
| Build Fingerprint | `Airtel-Xstream/HY0001-Airtel/HY00A:10/QTG1.200217.001/C9.5.0-20240531:user/release-keys` |

---

## How It Works

Unlike the Technicolor HSW4026ATL (which uses an unprotected content provider), the Skyworth HY0001 uses a **dynamically registered broadcast receiver** inside a system-UID app:

1. **`com.skyworth.sysctl.provider`** runs with `android.uid.system`
2. On `BOOT_COMPLETED`, its `BootCompletedReceiver` dynamically registers `SysCtlBroadcastReceiver` (not visible in static manifest analysis)
3. Listening action: **`com.skyworth.sysctl.action.ENABLE_ADB`**
4. Firing this broadcast sets:
   - `Settings.Global.adb_enabled=1`
   - `persist.sys.adb.enabled=true`
   - `persist.sys.usb.config=adb`
   - `service.adb.tcp.port=5555`
   - Writes `/vendor/tvcertificate/skflag/enable_adb_flag`

### Permission Quirk

The broadcast is gated by a custom install-time permission: `com.skyworth.sysctl.permission.broadcast`. Running `am broadcast` from shell fails, **but** any APK that declares this permission in its manifest gets it granted automatically at install time. No special signatures or system-level access needed.

### After Connecting via ADB

Once ADB is enabled and you've connected, disable Airtel's middleware and OTA updaters to prevent them from reverting your changes:

```bash
adb shell pm disable-user --user 0 com.airtel.tv
adb shell pm disable-user --user 0 com.tataelxsi.icx
adb shell pm disable-user --user 0 com.airtel.fti
adb shell pm disable-user --user 0 com.skw.ota.update
adb shell pm disable-user --user 0 com.firmware.update
adb shell pm disable-user --user 0 com.apps.updater
```

> **Note:** `com.tataelxsi.icx` is a Tata Elxsi telemetry package that also acts as a launcher watcher — disable it before installing any third-party launcher. There is no `com.airtel.adbrecon` stock package on these boxes (earlier versions of this guide incorrectly referenced it).

---

## Usage

### Option A: Pre-built APK

Download `ADBTrigger.apk` from this folder and install it on the STB via Play Store file transfer, SFTTV, or any other method described in the [main guide](../README.md).

Open the app — it sends the broadcast and ADB enables immediately. Then connect from your computer:

```bash
adb connect <STB_IP>:5555
```

### Option B: Build from Source

```powershell
# Windows PowerShell (adjust paths for your SDK)
$SDK = "$env:LOCALAPPDATA\Android\Sdk"
$BT  = "$SDK\build-tools\36.0.0"
$AJ  = "$SDK\platforms\android-34\android.jar"
$JDK = "C:\Program Files\Java\jdk-21"
$P   = "path\to\skyworth-hy0001"

& "$JDK\bin\javac.exe" -source 8 -target 8 -bootclasspath $AJ `
    -d "$P\classes" "$P\src\com\skyworth\adbtrigger\MainActivity.java"

& "$BT\d8.bat" --min-api 21 --output "$P\out" `
    (Get-ChildItem "$P\classes" -Recurse -Filter "*.class" | % { $_.FullName })

& "$BT\aapt2.exe" link -I $AJ --manifest "$P\AndroidManifest.xml" `
    --min-sdk-version 21 --target-sdk-version 29 -o "$P\app-unaligned.apk"

& "$JDK\bin\jar.exe" uf "$P\app-unaligned.apk" -C "$P\out" classes.dex

& "$BT\zipalign.exe" -f 4 "$P\app-unaligned.apk" "$P\app-aligned.apk"

# Generate keystore (first time only)
& "$JDK\bin\keytool.exe" -genkeypair -keystore "$P\ks.jks" -alias a `
    -keyalg RSA -keysize 2048 -validity 10000 `
    -storepass android -keypass android -dname "CN=adbtrigger"

& "$BT\apksigner.bat" sign --ks "$P\ks.jks" --ks-pass pass:android `
    --key-pass pass:android --out "$P\ADBTrigger.apk" "$P\app-aligned.apk"
```

---

## After ADB Is Enabled

1. Disable Airtel middleware and OTA updaters (see [After Connecting via ADB](#after-connecting-via-adb) above)

2. Follow the [CleanYourTV Debloat Guide](../CLEANYOURTV_GUIDE.md) for full debloat — verify package names with `pm list packages` first, as some Technicolor-specific packages won't exist on Skyworth.

### Troubleshooting: Connection Refused (10061)

If `adb connect` gives "connection refused" after running ADBTrigger:
- Wait ~30 seconds after boot before opening ADBTrigger (the broadcast receiver registers dynamically on `BOOT_COMPLETED`)
- Reboot the box after triggering so `init` reads the flag file and starts `adbd` on port 5555
- Verify the broadcast permission exists on your firmware:
  ```bash
  dumpsys package com.skyworth.sysctl.provider | grep -A 5 "com.skyworth.sysctl.permission.broadcast"
  ```
- If your firmware patched the permission, and you have console access (uid 2000), you can bypass the RSA popup by injecting your ADB key directly — see [issue #3](https://github.com/naviyanka/EnableGreyedADB/issues/3) for details.

### Troubleshooting: Stuck at "Signal Lock Unsuccessful" after a factory reset

A factory reset keeps ADB enabled (the flag lives in the vendor reserve and survives the wipe), but it drops the box back into first-boot setup — which stalls at "Signal Lock Unsuccessful" when no dish is attached. To get past it without a dish: at that screen, press and **hold** the remote key at the bottom-right of the keypad, right next to `0`, until a settings panel opens on the right, then continue setup to the home screen. See the [CleanYourTV recovery notes](../CLEANYOURTV_GUIDE.md) for the full write-up. (Reported by @rahul87878, [issue #19](https://github.com/naviyanka/EnableGreyedADB/issues/19).)

---

## Key Differences from Technicolor HSW4026ATL

| | Technicolor HSW4026ATL | Skyworth HY0001 |
|---|---|---|
| Android | 11 (SDK 30) | 10 (SDK 29) |
| Exploit type | Unprotected content provider write | Custom permission broadcast |
| Attack surface | `content://com.technicolor.contentprovider` | `com.skyworth.sysctl.action.ENABLE_ADB` |
| Why it works | Provider has no read/write permissions | Broadcast permission granted at install time |
| Persistence | Content provider write survives reboot | Flag file + persist props survive reboot |
| Watchdog | OTA updaters (disable 3 packages) | OTA + Airtel middleware (disable 6 packages) |
| Trigger | Accessibility Service writes + starts services | Single broadcast intent from any app |
