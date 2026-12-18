# Security Policy

## Supported version
The current repository version on the default branch is the supported educational version.

## Reporting a vulnerability
Please do not publish sensitive exploit details in a public issue. Contact the repository maintainer privately using the contact method listed in the GitHub profile.

## Security controls
- Upload size and extension restrictions.
- Image verification and dimension limit.
- Random internal handling is avoided; uploaded bytes are processed in memory.
- Parameterized SQLite queries.
- API key stored server-side in environment variables.
- No automatic URL opening or destination fetching.
- Camera access requires browser permission and is not recorded.
- Basic security response headers.

## Safe use
Use only on QR codes and sample data you are authorized to inspect. Do not use this project to access systems without permission. It is not a guarantee that any URL is safe.
