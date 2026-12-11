# Device Compatibility

Community-tested devices for EnableGreyedADB exploits.

| Device | Model | Android | Chipset | Exploit | Status | Contributor |
|--------|-------|---------|---------|---------|--------|-------------|
| Airtel Xstream Smart Box | Technicolor HSW4026ATL | 11 | Broadcom BCM72180 | Content provider write | Working (reproduced) | [@naviyanka](https://github.com/naviyanka), [@G-Venkatakrishna](https://github.com/G-Venkatakrishna) |
| Airtel Xstream Box | Skyworth HY0001 (MStar) | 10 | MStar (inferred) | Broadcast receiver | Working (1 report) | [@Im-1ucky](https://github.com/Im-1ucky) |
| Airtel Xstream Box | Skyworth HY0001 (MediaTek) | 10 | MediaTek (inferred) | Unknown | Failed (1 report) | [@pankajsharmamp](https://github.com/pankajsharmamp) |
| Airtel Xstream IPTV Box | Technicolor UIW4078ATL | 14 | Unknown | None found | Untested (sideloading blocked) | [@TechMorgan](https://github.com/TechMorgan), [@bharathraj0643](https://github.com/bharathraj0643) |

## Notes

- **Chipset inference:** Where chipset is listed as "inferred", identification is based on firmware package names, not direct hardware inspection.
- **UIW4078ATL:** Community members reported the unknown sources Settings page appears blank, preventing sideloading. No exploit path has been tested. The "untested" status reflects that the exploit hasn't been attempted, not that the device has been confirmed unsupported.
- **HY0001 variants:** The same model number is used for units with different SoCs. The MediaTek variant was identified by the presence of `android.autoinstalls.config.mediatek.androidstb` in the package list.

## Contributing

Tested on a device not listed here? Open a [device report](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=device-report.yml).

**Privacy:** Do not include serial numbers, MAC addresses, or account identifiers in your report.

## Data format

Machine-readable data is in [compatibility.json](compatibility.json).
