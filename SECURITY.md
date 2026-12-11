# Security Policy

## Scope

This project documents security research on consumer Android TV set-top boxes that restrict owner access to their own devices. The exploits documented here affect operator-locked firmware configurations, not the Android platform itself.

## Reporting a Vulnerability

### In This Project's Code

If you discover a vulnerability in this project's code, build pipeline, or release process (e.g., the APK could be used maliciously, or the signing/release chain could be compromised), please report it via [GitHub private vulnerability reporting](https://github.com/naviyanka/EnableGreyedADB/security/advisories/new).

> **Note:** GitHub private vulnerability reporting needs to be enabled in the repository's Security settings by the maintainer. If the link above doesn't work, open a regular issue titled "Security concern" and describe the category of issue without including sensitive technical details. The maintainer will follow up privately.

### In Device Firmware

If you discover a new exploit or security weakness on a device:

1. **Device owner access bypasses** (enabling ADB, disabling operator restrictions on your own device): These are the core focus of this project. Document them in a [Research Contribution](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=research-contribution.yml) issue.

2. **Remote vulnerabilities or data exfiltration**: If you discover a vulnerability that could affect device security beyond local ADB access (e.g., remote code execution, unauthorized data access, network-exploitable flaws), please coordinate disclosure with the device manufacturer before publishing. Do not post these in GitHub issues without coordination.

## Documented Vulnerabilities

### Technicolor HSW4026ATL — Unprotected Content Provider

The `com.technicolor.contentprovider` in Technicolor firmware stores security-sensitive device configuration (including the ADB enable flag) in an unprotected SQLite-backed content provider. Any installed app can read and write to it without any permissions. This is an access control failure in vendor firmware.

**Status:** Documented. No CVE filed. The maintainer is open to coordinated disclosure with Technicolor/Vantiva.

### Skyworth HY0001 — Weakly-Gated Broadcast Receiver

The `com.skyworth.sysctl.provider` package dynamically registers a broadcast receiver that enables ADB when it receives `com.skyworth.sysctl.action.ENABLE_ADB`. The broadcast is gated by `com.skyworth.sysctl.permission.broadcast`, a custom install-time permission that any app receives automatically by declaring it in its manifest.

**Status:** Documented. No CVE filed.

## Responsible Disclosure

This project follows responsible disclosure principles:

- We document exploits that enable device owners to access their own hardware
- We do not publish credentials, tokens, signing keys, or private data
- We do not develop or document techniques for remote exploitation
- We do not expand automated security-bypass capabilities beyond what is needed to enable ADB
- We credit all researchers who contribute findings

## Safety Guarantees

All documented techniques in this repository:

- Are reversible (factory reset always restores the device)
- Do not modify system partitions or boot images
- Do not require root access or bootloader unlock
- Use `pm disable-user --user 0` (reversible) instead of `pm uninstall` (destructive) for system packages
