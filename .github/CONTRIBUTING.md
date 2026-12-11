# Contributing

## Share a device observation

1. Check the [device database](../devices/) and [existing issues](https://github.com/naviyanka/EnableGreyedADB/issues).
2. Use the [device report form](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=device-report.yml). Include the exact model, Android version, firmware if known, and the source commit or APK checksum if available.
3. Describe the observed result in a few sentences. Say which details are reported, inferred, or unknown. One failed attempt is useful evidence for that unit.

Keep public reports small. Share only selected, redacted lines when needed. Remove account details, serial numbers, network addresses, keys, credentials, and other identifiers. Use the [security policy](../SECURITY.md) for unpublished vulnerabilities.

## Submit a documentation or data change

Fork the repository and open a pull request against `master`. Keep the change focused. Update both [compatibility files](../devices/) when an observation changes. Credit the person who made the observation and link directly to their issue or comment. Specify what was tested and distinguish a device report from validation of a particular APK.

Run the documentation checks from the repository root:

```sh
python -m pip install -r tests/requirements.txt
python -m unittest discover -s tests
```

The documentation checks do not need an Android SDK. Use the [bug form](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=bug-report.yml) for reproducible project defects and the [feature form](https://github.com/naviyanka/EnableGreyedADB/issues/new?template=feature-request.yml) for improvements.
