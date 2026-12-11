# Contributing to EnableGreyedADB

Thanks for your interest in contributing! This project grows through community research and testing on real hardware.

## How to Contribute

### Report Your Device

The most valuable contribution is testing on hardware we haven't seen yet. Use the **[Device Compatibility Report](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=device-report.yml)** issue template.

Even a failed test is useful — it tells us which devices need different approaches.

### Share a New Exploit

If you discover a new way to enable ADB on a device, use the **[Research Contribution](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=research-contribution.yml)** template. Include:
- The attack surface (content provider, broadcast receiver, service, etc.)
- Why it works (permission gap, unprotected component, etc.)
- Steps to reproduce
- Source code if you built an APK

Successful exploits are added to the repo with full contributor credit.

### Fix a Bug or Improve Documentation

1. Fork the repo
2. Create a branch (`fix/description` or `docs/description`)
3. Make your changes
4. Open a pull request with a clear description

### What We're Looking For

- Device compatibility reports (any device, any result)
- New exploit paths for untested hardware
- Documentation improvements and corrections
- Build script improvements (especially Linux/macOS support)
- Translations of guides

## Guidelines

### Safety Rules

- **Never** include techniques that modify system partitions or boot images
- **Never** include credentials, tokens, signing keys, or private data
- All exploits must be reversible (factory reset must always work)
- Use `pm disable-user --user 0`, never `pm uninstall` on system packages

### Privacy

Do NOT include in reports:
- Device serial numbers
- MAC addresses
- Wi-Fi passwords or SSIDs
- Account credentials or tokens
- Private IP addresses beyond the local subnet

### Code Style

- Java source targets Java 8 (source/target 8)
- No external dependencies — APKs must be standalone
- Include `LEANBACK_LAUNCHER` category for TV home screen visibility
- Display all output on-screen (not just logcat) since users don't have ADB yet

### Commit Messages

Use clear, descriptive commit messages. Include what changed and why.

### Attribution

All contributors are credited in the [Tested Devices](../README.md#tested-devices) table and in device-specific READMEs. If your contribution is merged, you'll be listed with a link to your GitHub profile and the original issue/PR.

## Building from Source

See the [Building from Source](../README.md#building-from-source) section in the README for build instructions.

Requirements:
- Java JDK 17+ (21 recommended)
- Android SDK Build Tools 33+
- Android platform (android-29 or higher)

## Questions?

Open a [Feature Request](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=feature-request.yml) or start a discussion in the Issues tab.
