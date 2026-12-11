# Development candidate

This branch proposes a read-only Android TV diagnostic application. It reads the Android debugging setting and, after **Run local checks**, attempts one short connection to the fixed local port 5555. It sends no application data, reads no vendor data or window content, and never changes device settings. A reachable port cannot identify or authenticate ADB. A failed or unavailable check never triggers another action.

The candidate replaces the historical application behavior. It drops the accessibility service, automatic clicks, provider writes, shell execution, and overlays. It cannot enable debugging. The historical APKs and research documents remain in the repository for reference. The candidate does not validate historical device reports.

## Build and test

Use Linux, Temurin 21, Python 3, and Android SDK Command-line Tools installed as `cmdline-tools/latest`. Use SDK platform 34 and build-tools 35.0.0. Accept the SDK licenses through SDK Manager when preparing your own SDK installation.

```sh
"$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager" "platforms;android-34" "build-tools;35.0.0"
bash app/build-development.sh /tmp/enablegreyedadb-development
```

Choose a new output directory outside the checkout for each build. The script executes JVM tests, builds the APK, signs with a disposable development key, checks the packaged manifest, and verifies APK signatures from API 21. The artifact directory contains the APK, SHA-256, signer verification, packaged manifest, and checkout metadata. Keep the development keystore outside the artifact directory. Use a fresh clone or clean worktree for source provenance.

The CI development APK retains the historical application ID and uses version code 12. Its disposable signer cannot upgrade a historical install or another CI build. Use a clean test device or emulator. A future release requires a separately managed release key and independent validation. No release or companion APK is produced here.

## Hardware checklist

- Verify the artifact hash and signer before install. Confirm launch, TV navigation, and the absence of an accessibility service or prompts to change settings.
- Confirm no checks run on launch. Use **Run local checks** to initiate one probe. Compare the two diagnostic fields with independently known local state.
- Cancel or leave the activity during a check and confirm no late result replaces the cancelled state. Repeat after reopening.
- Confirm the screen reports only the setting state and probe outcome, with no device identifiers, addresses, or vendor data.
- Exercise fresh installs on API 21–23 and a newer Android TV emulator. Use the physical HSW4026ATL for OEM UI and diagnostic accuracy. Do not infer hardware compatibility from emulator results.
