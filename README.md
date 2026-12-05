# Log Toolkit

## Tech Stack
* Python 3.12+ (standard library: re, dataclasses, datetime, ipaddress, argparse)
* pytest (testing)
* Ruff (linting and formatting)
* GitHub Actions (CI)

## v1.0 - Log Parser and Analyser
- Two stage pipeline
- Parse raw entries (auth/web logs)
- Run targeted checks


## Roadmap:
- Parsing: Regex, log formats, timestamps, normalisation
- Analysis: Detection rules, thresholds, sliding windows, ATT&CK
- Filtering: Querying by IP, time range, severity; CIDR matching
- Redacting: PII, hashing vs masking (e.g. replace IPs with consistent pseudonyms so patterns survive)
- Exporting: JSON/CSV, structured output that a SIEM could ingest
- Alerting: Severity scoring, deduplication, sending to email/Slack/webhooks, alert fatigue