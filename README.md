# EnableGreyedADB

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub issues](https://img.shields.io/github/issues/naviyanka/EnableGreyedADB)](https://github.com/naviyanka/EnableGreyedADB/issues)

**Enable greyed-out USB Debugging on operator-locked Android TV set-top boxes — no root, no bootloader unlock.**

This project started as one person's research into their own Airtel Xstream box and has grown into a community-driven effort covering multiple hardware variants. Working exploits exist for two device families, with community testing ongoing for others.

> **If this project helped you unlock your device, consider giving it a star** — it helps others find it.

---

## Quick Start

**1. Which device do you have?**

| If your model is... | Use this guide |
|---------------------|---------------|
| **Technicolor HSW4026ATL** (Airtel Xstream Smart Box, Android 11) | [Technicolor Guide](#step-by-step-guide) below |
| **Skyworth HY0001** (Airtel Xstream Box, Android 10) | [`skyworth-hy0001/`](skyworth-hy0001/) |
| **Something else** | Check [Device Compatibility](devices/) or [find your own exploit](EXPLOIT_METHODOLOGY.md) |

**2. Don't know your model?** Go to `Settings > Device Preferences > About > Model`.

**3. Already have ADB enabled?** Skip to the [Debloat Guide](CLEANYOURTV_GUIDE.md).

---

## Tested Devices

| Manufacturer | Model | Android | Exploit | Status | Guide | Contributor |
|-------------|-------|---------|---------|--------|-------|-------------|
| Technicolor | HSW4026ATL | 11 | Content provider | Reproduced | [Guide](#step-by-step-guide) | [@naviyanka](https://github.com/naviyanka), [@G-Venkatakrishna](https://github.com/G-Venkatakrishna) |
| Skyworth | HY0001 (MStar) | 10 | Broadcast intent | Reported | [Guide](skyworth-hy0001/) | [@Im-1ucky](https://github.com/Im-1ucky) |
| Skyworth | HY0001 (MediaTek) | 10 | *Investigating* | Failed (1 report) | [Issue #3](https://github.com/naviyanka/EnableGreyedADB/issues/3) | [@pankajsharmamp](https://github.com/pankajsharmamp) |
| Technicolor | UIW4078ATL | 14 | *None found* | Unsupported | [Issue #1](https://github.com/naviyanka/EnableGreyedADB/issues/1) | [@TechMorgan](https://github.com/TechMorgan) |

**Tested on a different device?** Open a [Device Compatibility Report](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=device-report.yml) — even failed tests help the community.

Full database with chipset details, verification levels, and evidence links: [`devices/`](devices/)

---

## Table of Contents

- [Background](#background)
- [What You Need](#what-you-need)
- [Step-by-Step Guide](#step-by-step-guide) (Technicolor HSW4026ATL)
- [How It Works](#how-it-works)
- [Building from Source](#building-from-source)
- [Troubleshooting](#troubleshooting)
- [After ADB: Debloat Guide](#after-adb-debloat-guide)
- [Different Device? Find Your Own Exploit](#different-device-find-your-own-exploit)
- [Research History and Credits](#research-history-and-credits)
- [Contributing](#contributing)

---

## Background

On certain operator-locked Android TV set-top boxes (like the Airtel Xstream Smart Box), the **USB Debugging** toggle in Developer Options is greyed out and cannot be enabled through the UI. The operator disables it via device policy to prevent sideloading and debugging.

However, the Technicolor firmware exposes a content provider (`content://com.technicolor.contentprovider`) that stores device configuration including the ADB flag. By writing to this content provider from an Accessibility Service (which has elevated privileges), we can flip `adb_enabled` to `1` and get a working ADB connection over the network.

Once ADB is enabled, you can connect from your computer and have full shell access to the device.

---

## What You Need

| Item | Purpose |
|------|---------|
| Airtel Xstream Smart Box (or similar Technicolor STB) | The target device |
| USB keyboard | Navigate the STB UI and take screenshots |
| USB mouse (optional) | Easier navigation |
| Android phone | Transfer files to/from STB |
| Computer with ADB installed | Connect to the STB after enabling ADB |
| Wi-Fi network | Both STB and computer on same network |

---

## Step-by-Step Guide

> This guide is for the **Technicolor HSW4026ATL**. For Skyworth HY0001, see [`skyworth-hy0001/`](skyworth-hy0001/).

### Step 1: Factory Reset (optional)

If you haven't already, factory reset your STB to start clean:

**Settings > Device Preferences > Reset**

After reset, go through the initial setup. Connect to your Wi-Fi network and sign in to your Google account when prompted.

### Step 2: Access Settings

After setup, you'll be on the Airtel launcher which has limited options. To access full Android TV Settings:

1. Grab your **Airtel remote**
2. **Press and hold** the button at the **bottom-right** (next to the number `0`) — this is the **Options/Menu** button
3. While holding that, press the **Settings gear icon** button
4. This opens the full Android TV Settings menu

### Step 3: Install Play Store Apps

From the Settings menu:

1. Navigate to **Apps > See all apps > Google Play Store > Open**
2. Sign in if prompted
3. Search for and install **"Send Files to TV" (SFTTV)** by Yablio

> This app lets you transfer files between your phone and the STB over Wi-Fi.

Also install **SFTTV** on your Android phone from the Play Store.

### Step 4: Take a Screenshot

You need to get the `EnableADB.apk` file onto the STB. Since there's no file manager or browser access yet, we use a creative workaround:

1. **Attach a USB keyboard** to the STB
2. Press **`Ctrl + Windows + S`** on the keyboard — this captures a screenshot on the STB
3. A small preview appears in the bottom-left corner of the screen
4. **Hover your mouse** over it (or right-click on it)
5. You'll see a **Share** option — click it
6. Choose **"Send Files to TV"** from the share menu

This sends the screenshot from the STB to your phone via SFTTV. The point isn't the screenshot itself — it's to establish a connection between the STB and phone via SFTTV.

### Step 5: Transfer the APK

Now that SFTTV is working between your phone and STB:

**Option A: Use the pre-built APK**

1. Download `EnableADB.apk` from the [latest release](https://github.com/naviyanka/EnableGreyedADB/releases) (or from [`app/EnableADB.apk`](app/EnableADB.apk))
2. Open SFTTV on your phone
3. Send the APK to the STB

**Option B: Build the APK yourself** — see [Building from Source](#building-from-source)

### Step 6: Install the APK on STB

On the STB:

1. Open SFTTV (or your file manager)
2. Find the received `EnableADB.apk` file
3. Tap on it > **Open**
4. Choose **"Package Installer"** when prompted
5. Allow installation from unknown sources if asked
6. Install and **Open** the app

The app shows a status screen with several buttons. You don't need to press anything yet — the magic happens via the Accessibility Service.

### Step 7: Enable the Accessibility Service

This is the key step:

1. Using your remote, navigate to **Settings > Device Preferences > Accessibility**
2. Find **"ADB Enable v11"** in the list
3. **Enable it**

Once enabled, the Accessibility Service runs automatically and:
- Writes to the Technicolor content provider to set `adb=1`
- Triggers system services that read the ADB flag
- Attempts shell commands to start `adbd`
- Opens Developer Options and tries to click the USB Debugging toggle via UI automation
- Confirms ADB is enabled by checking port 5555

**A green overlay will appear on screen showing the progress.** Look for the line `PORT 5555=OPEN!!!` — that means ADB is running.

### Step 8: Connect via ADB

On your computer (same Wi-Fi network as the STB):

```bash
# Find STB IP in Settings > Network & Internet > [Your WiFi] > IP Address
adb connect <STB_IP>:5555

# Verify
adb devices

# Get a shell
adb shell
```

You now have full ADB access.

---

## How It Works

The app uses a multi-phase approach since different devices may respond to different methods:

### Phase 1: Content Provider Exploit

The Technicolor firmware includes an unprotected content provider at `content://com.technicolor.contentprovider`. It stores key-value pairs in a SQLite table called `tch_info`, including the `adb` flag.

The app writes `adb=1` to this provider using multiple methods:
- `INSERT` on the base URI
- `INSERT` on the `/info` URI
- `UPDATE` with different WHERE clauses
- `DELETE` + re-`INSERT`

When the system reads this value, it enables ADB.

### Phase 2: Service Triggers

The app starts Technicolor system services that read the content provider and apply the ADB setting:
- `EnableService` — the primary service that reads and applies device config
- `AtlSystemService` — Airtel's system service
- `TchVendorIntfService` — Technicolor vendor interface
- Sends `BOOT_COMPLETED` broadcast to trigger config reload

### Phase 3: Shell Commands

Direct shell attempts (may work if the content provider alone doesn't):
```
settings put global adb_enabled 1
setprop persist.sys.usb.config adb
start adbd
```

### Phase 4: UI Automation

As a last resort, the Accessibility Service:
1. Opens Developer Options
2. Finds the "USB Debugging" toggle in the accessibility tree
3. Clicks it programmatically (bypassing the greyed-out UI state)
4. Automatically confirms any "Allow USB debugging?" dialog

---

## Building from Source

### Prerequisites

- **Java JDK 17+** (21 recommended)
- **Android SDK** with Build Tools 33+ and platform `android-29` or higher

### Windows (PowerShell)

```powershell
$SDK = "$env:LOCALAPPDATA\Android\Sdk"
$BT  = "$SDK\build-tools\36.0.0"
$AJ  = "$SDK\platforms\android-34\android.jar"
$JDK = "C:\Program Files\Java\jdk-21"
$P   = "path\to\EnableGreyedADB\app"

& "$JDK\bin\javac.exe" -source 8 -target 8 -bootclasspath $AJ `
    -d "$P\classes" `
    "$P\src\com\debloat\adbaccess\AdbService.java" `
    "$P\src\com\debloat\adbaccess\MainActivity.java"

& "$BT\d8.bat" --min-api 21 --output "$P\out" `
    (Get-ChildItem "$P\classes" -Recurse -Filter "*.class" | % { $_.FullName })

& "$BT\aapt2.exe" compile --dir "$P\res" -o "$P\compiled_res.zip"

& "$BT\aapt2.exe" link -I $AJ --manifest "$P\AndroidManifest.xml" `
    --min-sdk-version 21 --target-sdk-version 29 -o "$P\app-unaligned.apk" "$P\compiled_res.zip"

& "$JDK\bin\jar.exe" uf "$P\app-unaligned.apk" -C "$P\out" classes.dex

& "$BT\zipalign.exe" -f 4 "$P\app-unaligned.apk" "$P\app-aligned.apk"

# Generate keystore (first time only)
& "$JDK\bin\keytool.exe" -genkeypair -keystore "$P\ks.jks" -alias a `
    -keyalg RSA -keysize 2048 -validity 10000 `
    -storepass android -keypass android -dname "CN=debloat"

& "$BT\apksigner.bat" sign --ks "$P\ks.jks" --ks-pass pass:android `
    --key-pass pass:android --out "$P\EnableADB.apk" "$P\app-aligned.apk"
```

### Linux / macOS

```bash
SDK="$HOME/Android/Sdk"
BT="$SDK/build-tools/36.0.0"
AJ="$SDK/platforms/android-34/android.jar"
P="path/to/EnableGreyedADB/app"

javac -source 8 -target 8 -bootclasspath "$AJ" \
    -d "$P/classes" \
    "$P/src/com/debloat/adbaccess/AdbService.java" \
    "$P/src/com/debloat/adbaccess/MainActivity.java"

"$BT/d8" --min-api 21 --output "$P/out" $(find "$P/classes" -name "*.class")

"$BT/aapt2" compile --dir "$P/res" -o "$P/compiled_res.zip"

"$BT/aapt2" link -I "$AJ" --manifest "$P/AndroidManifest.xml" \
    --min-sdk-version 21 --target-sdk-version 29 -o "$P/app-unaligned.apk" "$P/compiled_res.zip"

jar uf "$P/app-unaligned.apk" -C "$P/out" classes.dex

"$BT/zipalign" -f 4 "$P/app-unaligned.apk" "$P/app-aligned.apk"

keytool -genkeypair -keystore "$P/ks.jks" -alias a \
    -keyalg RSA -keysize 2048 -validity 10000 \
    -storepass android -keypass android -dname "CN=debloat"

"$BT/apksigner" sign --ks "$P/ks.jks" --ks-pass pass:android \
    --key-pass pass:android --out "$P/EnableADB.apk" "$P/app-aligned.apk"
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Screenshot shortcut doesn't work | Try `Ctrl + Win + S` or `Ctrl + Shift + S`. Some STBs use different combos. |
| SFTTV can't find the STB | Ensure both devices are on the same Wi-Fi network. |
| APK won't install | Go to Settings > Security > Unknown sources > Enable for SFTTV or the file manager. |
| Accessibility Service not listed | Reboot the STB after installing the APK. |
| ADB doesn't enable (port 5555 closed) | Try rebooting the STB. The content provider write persists and may take effect on next boot. |
| `adb connect` refused | Check the STB's IP address. Ensure your computer is on the same network. |
| ADB works but disconnects after reboot | The content provider write should persist across reboots. If not, re-enable the Accessibility Service. |
| Launcher not working after install | Disable BOTH `com.airtel.tv` AND `com.tataelxsi.icx` BEFORE installing any launcher. See [Debloat Guide](CLEANYOURTV_GUIDE.md). |

---

## After ADB: Debloat Guide

Once ADB is enabled, you can fully debloat and customize your Airtel Xstream Smart Box using the [CleanYourTV](https://github.com/Gathin23/cleanyourtv) launcher.

**[Read the CleanYourTV Debloat Guide](CLEANYOURTV_GUIDE.md)** — includes:
- Safely disabling ~40 bloatware packages
- Performance optimization for 1.5GB RAM
- Locking down OTA updates
- Fixing Chromecast after debloat
- A ready-to-use **AI prompt** that automates the entire process
- Full restore script

Credit to [@Gathin23](https://github.com/Gathin23) for the [CleanYourTV](https://github.com/Gathin23/cleanyourtv) launcher.

---

## Different Device? Find Your Own Exploit

The exploits in this repo are specific to their tested hardware. If you have a different set-top box, the same content provider or broadcast receiver may not exist — but the **methodology** is universal.

**[Read the Exploit Methodology Guide](EXPLOIT_METHODOLOGY.md)** — documents:
- Our full reverse engineering journey (11 app versions from first recon to working exploit)
- A universal 8-step methodology for probing any Android TV device
- Code snippets for every reconnaissance step
- A ready-to-use **[AI prompt](EXPLOIT_METHODOLOGY.md#universal-ai-prompt-for-any-device)** that builds recon APKs for your device
- Manufacturer-specific tips (Skyworth/MStar, ARRIS, Amlogic, Vantiva)

---

## Research History and Credits

This project began in November 2026 as personal research by [@naviyanka](https://github.com/naviyanka) into their own Airtel Xstream Smart Box (Technicolor HSW4026ATL). The original exploit was developed through 11 iterations of reconnaissance and testing, using [Claude (AI)](https://claude.com) as a reverse engineering partner.

The project has since grown through community contributions:

| Contributor | Contribution |
|------------|-------------|
| [@naviyanka](https://github.com/naviyanka) | Original Technicolor exploit, all documentation, project maintenance |
| [@Im-1ucky](https://github.com/Im-1ucky) | Discovered Skyworth HY0001 broadcast exploit — a completely different attack surface |
| [@G-Venkatakrishna](https://github.com/G-Venkatakrishna) | Independently confirmed HSW4026ATL exploit, discovered second launcher watcher (`com.tataelxsi.icx`), documented system app reinstall technique |
| [@pankajsharmamp](https://github.com/pankajsharmamp) | Tested on HY0001 MediaTek variant, shared full package list revealing hardware diversity |
| [@TechMorgan](https://github.com/TechMorgan) | Researched UIW4078ATL (Android 14), confirmed as different device class |
| [@bharathraj0643](https://github.com/bharathraj0643) | Additional UIW4078ATL testing |
| [@Arnav-Sood03](https://github.com/Arnav-Sood03) | UIW4078ATL research participation |

The debloat workflow builds on [Gathin23/cleanyourtv](https://github.com/Gathin23/cleanyourtv).

---

## Contributing

See [CONTRIBUTING.md](.github/CONTRIBUTING.md) for guidelines.

**Quick links:**
- [Report your device](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=device-report.yml)
- [Report a bug](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=bug-report.yml)
- [Share a new exploit](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=research-contribution.yml)
- [Security policy](SECURITY.md)

---

## Disclaimer

This tool is provided for **educational and personal use** on devices you own. Enabling ADB bypasses operator restrictions. Use responsibly and at your own risk. All techniques documented here are reversible via factory reset.

---

## License

MIT License. See [LICENSE](LICENSE) for details.
