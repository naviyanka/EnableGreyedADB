# ADB Diagnostics — Experimental Development Candidate

Read-only diagnostic companion for the EnableGreyedADB project.

**Package:** `com.debloat.adbdiagnostics`
**Status:** Experimental, unvalidated on physical hardware

## What it does

- Displays Android version and API level.
- Reads the system `adb_enabled` setting (does not change it).
- Attempts one localhost TCP connection to port 5555 on explicit user request.
- Shows results on screen with a copy-to-clipboard button.

## What it does not do

- Does not enable ADB or change any device setting.
- Does not use an Accessibility Service.
- Does not write to content providers.
- Does not execute shell commands.
- Does not send data off-device.
- Does not collect serial numbers, MAC addresses, or vendor data.
- Does not replace or modify the historical EnableADB.apk.

## Why a separate package

This application uses `com.debloat.adbdiagnostics`, distinct from the historical `com.debloat.adbaccess`. Both can be installed simultaneously. The historical research APK and this diagnostic companion serve different purposes and have different signing certificates.

## Experimental status

This is a development candidate. It has not been validated on physical hardware. Do not distribute it as a release. The CI artifact uses a disposable signing certificate that expires and cannot upgrade any other installation.

## Build and test

Requires Linux, Temurin 21, Python 3, and Android SDK with platform 34 and build-tools 35.0.0.

```sh
"$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager" "platforms;android-34" "build-tools;35.0.0"
bash app/build-development.sh /tmp/adbdiagnostics-development
```

The script runs JVM behavioral tests, builds the APK, signs with a disposable key, verifies signatures from API 21, checks the packaged manifest, and validates source patterns against a forbidden-surface guard.

## Java 8 target note

The build uses `--release 8` for broad compatibility. JDK 21 warns that Java 8 target is obsolete. Migration to `--release 11` is safe when convenient — d8 desugars Java 11 features for API 21+. Not urgent before hardware validation.

## Hardware validation

Before any release decision, test on a physical Technicolor HSW4026ATL. See the hardware test guide in the PR description.
