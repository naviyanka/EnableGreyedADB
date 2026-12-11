# Changelog

## Diagnostic companion (PR #8)

- Added optional read-only diagnostic companion (`com.debloat.adbdiagnostics`), separate from the original application.
- Reads the Android debugging setting and tests local port 5555 reachability on explicit user request.
- Does not enable ADB, change device settings, or use an accessibility service.
- Source and CI build independently reviewed. Not validated on physical hardware.
- Closed superseded PR #4 and PR #9.

## Community documentation

- Added a device evidence database and a human-readable compatibility table.
- Added contribution and disclosure guidance, issue forms, and blocking documentation checks.
- Clarified the scope of the existing research artifacts and corrected attribution and evidence links.

## Original research and community reports

- [@naviyanka](https://github.com/naviyanka/EnableGreyedADB/blob/54fe6cd0bc9cf68212f3a417375575015a69e184/EXPLOIT_METHODOLOGY.md) documented personal Technicolor HSW4026ATL research and published the historical project artifacts.
- [@G-Venkatakrishna](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7578599104) confirmed the historical result on the reported HSW4026ATL firmware and documented a distinct launcher restriction.
- [@Im-1ucky](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7548099574) documented an independent Skyworth HY0001 finding.
- [Further reports](devices/) recorded a failure on another HY0001 unit and installation and Settings restrictions on UIW4078ATL.
