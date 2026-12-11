# Device Compatibility Database

Structured compatibility data for all tested devices. See [`compatibility.json`](compatibility.json) for the machine-readable database.

## Verification Levels

| Level | Meaning |
|-------|---------|
| **Maintainer verified** | Tested by the project maintainer on physical hardware |
| **Community reproduced** | Independently reproduced by a community member |
| **Community reported** | Reported by one community member; not independently verified |
| **Mixed results** | Works on some units but not others (firmware/hardware variants) |
| **Unsupported** | Confirmed not to work; different architecture or hardened firmware |

## Compatibility Matrix

| Manufacturer | Model | Chipset | Android | Operator | Exploit | Status | Guide | Contributors |
|-------------|-------|---------|---------|----------|---------|--------|-------|-------------|
| Technicolor | HSW4026ATL | Broadcom | 11 | Airtel | Content provider | Community reproduced | [Guide](../README.md) | [@naviyanka](https://github.com/naviyanka), [@G-Venkatakrishna](https://github.com/G-Venkatakrishna) |
| Skyworth | HY0001 | MStar | 10 | Airtel | Broadcast intent | Community reported | [Guide](../skyworth-hy0001/) | [@Im-1ucky](https://github.com/Im-1ucky) |
| Skyworth | HY0001 | MediaTek | 10 | Airtel | *Unknown* | Failed (1 report) | — | [@pankajsharmamp](https://github.com/pankajsharmamp) |
| Technicolor | UIW4078ATL | Unknown | 14 | Airtel | *None found* | Unsupported | — | [@TechMorgan](https://github.com/TechMorgan), [@bharathraj0643](https://github.com/bharathraj0643) |

### Important: Same Model, Different Hardware

The **Skyworth HY0001** ships with at least two different chipsets:
- **MStar** variant — broadcast exploit works (confirmed by [@Im-1ucky](https://github.com/Im-1ucky))
- **MediaTek** variant — broadcast exploit failed (reported by [@pankajsharmamp](https://github.com/pankajsharmamp))

You can identify your chipset by checking installed packages:
```bash
pm list packages | grep -E "mstar|mediatek|mtk|broadcom|bcm|amlogic"
```

## How to Contribute

Test results on any device are welcome. Use the **[Device Compatibility Report](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=device-report.yml)** issue template.

Even failed tests are valuable — they help map which devices need different approaches.
