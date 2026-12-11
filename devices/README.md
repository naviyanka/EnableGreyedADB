# Device observations

These records describe historical findings and individual reports. Each result applies to the configuration and evidence listed. All entries mark current application revisions as unvalidated. A model name can cover multiple hardware variants.

| Device | Android | Firmware | Evidence status |
| --- | --- | --- | --- |
| Technicolor HSW4026ATL | 11 | 5.0.2803-240304 | Historical reproduction |
| Skyworth HY0001 (reported MStar) | 10 | Unknown | Community discovery |
| Skyworth HY0001 (inferred MediaTek) | 10 | Unknown | Reported failure |
| Technicolor UIW4078ATL | 14 | Unknown | Unsupported configuration |

## Technicolor HSW4026ATL

Historical reproduction on the exact reported firmware. The separate launcher restriction was also documented. The report does not identify the APK by checksum. Exact model and firmware reported by the contributor.

- [@naviyanka — Original Technicolor research and project author](https://github.com/naviyanka/EnableGreyedADB/blob/54fe6cd0bc9cf68212f3a417375575015a69e184/EXPLOIT_METHODOLOGY.md)
- [@G-Venkatakrishna — Historical reproduction and firmware identification](https://github.com/naviyanka/EnableGreyedADB/issues/2)
- [@G-Venkatakrishna — Independent launcher watcher discovery](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7578599104)

## Skyworth HY0001 (reported MStar)

The Technicolor app failed on this unit. The same contributor later reported a separate Skyworth finding and a result that survived reboot. The packaged companion APK has no independent validation in this record. MStar identification reported by the contributor.

- [@Im-1ucky — Original failed Technicolor-app test and reported MStar identification](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7437144902)
- [@Im-1ucky — Independent Skyworth discovery and reported result](https://github.com/naviyanka/EnableGreyedADB/issues/2#issuecomment-7548099574)

## Skyworth HY0001 (inferred MediaTek)

One reporter observed a refused connection after trying ADBTrigger. Applies to the reported unit only. MediaTek inferred from package names in one report. Chipset not independently verified.

- [@pankajsharmamp — Single-unit failure report and package evidence](https://github.com/naviyanka/EnableGreyedADB/issues/3)

## Technicolor UIW4078ATL

Reports describe installation or Settings restrictions. This configuration is outside the documented supported scope. The reports do not establish the policy mechanism or a firmware-wide result. Model reported by two participants. Firmware and chipset not established.

- [@TechMorgan — Original model and installation restriction report](https://github.com/naviyanka/EnableGreyedADB/issues/1)
- [@bharathraj0643 — Additional observation on the same model](https://github.com/naviyanka/EnableGreyedADB/issues/1#issuecomment-7239225042)

The [JSON database](compatibility.json) records the structured data. Update both files when the evidence changes. CI checks the table against JSON. Submit new observations using the [device report form](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=device-report.yml). A failed or incomplete observation is useful when it includes the exact model and any known firmware or artifact revision.
