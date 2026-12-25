# EnableGreyedADB

EnableGreyedADB began as [@naviyanka’s](https://github.com/naviyanka/EnableGreyedADB/blob/54fe6cd0bc9cf68212f3a417375575015a69e184/EXPLOIT_METHODOLOGY.md) personal research into why USB debugging was greyed out on a Technicolor Airtel Xstream set-top box. Community contributors later reproduced the Technicolor finding on a documented firmware build, reported behavior on other variants, and independently documented a Skyworth finding.

**Start with your exact model and firmware.** The [device observations](devices/) distinguish historical results, individual failures, and configurations outside the documented scope. The APKs already in this repository are historical research artifacts. This documentation update provides no new application validation or release.

## Documented configurations

- **Technicolor HSW4026ATL, Android 11, firmware `5.0.2803-240304`** — historical community reproduction and a separate launcher restriction finding.
- **Skyworth HY0001 (Model `XStream-Smart-Box-002`), Android 10, firmware `QTG1.200217.001 C9.5.0-20240531`, platform `mt5221`** — independent community discovery on one reported unit.
- **Skyworth HY0001, inferred MediaTek variant, Android 10** — one reported failure. Firmware unknown.
- **Technicolor (Vantiva) UIW4078ATL, Android 14, firmware `14.48.048-261126`** — community-confirmed ADB enable via broadcast on Amlogic hardware. Same Technicolor content provider stack as HSW4026ATL.
- **Technicolor (Vantiva) UIW4078ATL, Android 14, firmware `14.46.046-251113`** — community-confirmed ADB enable from Termux on the box (no root, no sideload) on an older build. The bare broadcast alone did not take; an ordered sequence was required. See the [UIW4078ATL notes](uiw4078atl/).
- **ARRIS Xstream4_AR (VIP7220SIAI), Android 12, firmware `12.24.00.4.1`** — a new ARRIS/Amlogic platform reported outside the documented scope. No validated enablement path is known; tracked only. See the [device observations](devices/).

## Read the research

- [Original research and methodology](EXPLOIT_METHODOLOGY.md)
- [Technicolor UIW4078ATL (Android 14) research notes](uiw4078atl/)
- [Skyworth community research notes](skyworth-hy0001/)
- [Historical launcher and recovery notes](CLEANYOURTV_GUIDE.md)
- [Project history](CHANGELOG.md)

The archived tools and guides describe changes that can persist after reboot, alter device settings, or expose a debugging interface. Historical results apply to the reported configuration. Review the risks in [SECURITY.md](SECURITY.md) before evaluating any artifact. Work only on equipment you own or have permission to test.

## Contribute

Share device observations through the [device report form](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=device-report.yml). Include the model, firmware if known, the revision or artifact you tested, and a short description of what happened. Failed and incomplete observations are welcome. See [contributing](.github/CONTRIBUTING.md) for public report guidance and the [security policy](SECURITY.md) for unpublished vulnerabilities.

Thanks to [@G-Venkatakrishna](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7578599104) for reproducing the Technicolor work and documenting the second launcher watcher, [@Im-1ucky](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7548099574) for the independent Skyworth discovery, [@pankajsharmamp](https://github.com/naviyanka/EnableGreyedADB/issues/3) for the HY0001 failure report, [@TechMorgan and @bharathraj0643](https://github.com/naviyanka/EnableGreyedADB/issues/1) for UIW4078ATL observations, [@ArchaicScorer](https://github.com/naviyanka/EnableGreyedADB/issues/1#issuecomment-7953831547) for confirming the UIW4078ATL exploit and documenting the full component inventory, and [@rickjoeantony](https://github.com/naviyanka/EnableGreyedADB/issues/15) for confirming the method from Termux on the older `14.46.046-251113` build and documenting the ordered broadcast sequence. The launcher notes build on [CleanYourTV](https://github.com/Gathin23/cleanyourtv).

If the research helped you, consider starring the repository so you can find it again.

[MIT license](LICENSE)
