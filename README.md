# EnableGreyedADB

EnableGreyedADB began as [@naviyanka’s](https://github.com/naviyanka/EnableGreyedADB/blob/54fe6cd0bc9cf68212f3a417375575015a69e184/EXPLOIT_METHODOLOGY.md) personal research into why USB debugging was greyed out on a Technicolor Airtel Xstream set-top box. Community contributors later reproduced the Technicolor finding on a documented firmware build, reported behavior on other variants, and independently documented a Skyworth finding.

**Start with your exact model and firmware.** The [device observations](devices/) distinguish historical results, individual failures, and configurations outside the documented scope. The APKs already in this repository are historical research artifacts. This documentation update provides no new application validation or release.

## Documented configurations

- **Technicolor HSW4026ATL, Android 11, firmware `5.0.2803-240304`** — historical community reproduction and a separate launcher restriction finding.
- **Skyworth HY0001, reported MStar variant, Android 10** — independent community discovery on one reported unit. Firmware unknown.
- **Skyworth HY0001, inferred MediaTek variant, Android 10** — one reported failure. Firmware unknown.
- **Technicolor UIW4078ATL, Android 14** — reported installation and Settings restrictions. Outside the documented scope.

## Read the research

- [Original research and methodology](EXPLOIT_METHODOLOGY.md)
- [Skyworth community research notes](skyworth-hy0001/)
- [Historical launcher and recovery notes](CLEANYOURTV_GUIDE.md)
- [Project history](CHANGELOG.md)

The archived tools and guides describe changes that can persist after reboot, alter device settings, or expose a debugging interface. Historical results apply to the reported configuration. Review the risks in [SECURITY.md](SECURITY.md) before evaluating any artifact. Work only on equipment you own or have permission to test.

## Original application

The original [EnableADB.apk](app/EnableADB.apk) is the maintainer-tested research artifact for the Technicolor HSW4026ATL. See [installation and methodology](EXPLOIT_METHODOLOGY.md) for usage. This APK and all historical artifacts remain unchanged.

## Experimental diagnostic companion

A separate, optional, read-only diagnostic application (`com.debloat.adbdiagnostics`) is available in [app/src](app/). It reads the Android debugging setting and tests local port 5555 reachability on explicit user request. It does not enable ADB or change any device setting. Its source and CI build have been independently reviewed. It has not been validated on physical hardware. See [app/README.md](app/README.md) for details.

## Contribute

Share device observations through the [device report form](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=device-report.yml). Include the model, firmware if known, the revision or artifact you tested, and a short description of what happened. Failed and incomplete observations are welcome. See [contributing](.github/CONTRIBUTING.md) for public report guidance and the [security policy](SECURITY.md) for unpublished vulnerabilities.

Thanks to [@G-Venkatakrishna](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7578599104) for reproducing the Technicolor work and documenting the second launcher watcher, [@Im-1ucky](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7548099574) for the independent Skyworth discovery, [@pankajsharmamp](https://github.com/naviyanka/EnableGreyedADB/issues/3) for the HY0001 failure report, and [@TechMorgan and @bharathraj0643](https://github.com/naviyanka/EnableGreyedADB/issues/1) for UIW4078ATL observations. The launcher notes build on [CleanYourTV](https://github.com/Gathin23/cleanyourtv).

If the research helped you, consider starring the repository so you can find it again.

[MIT license](LICENSE)
