# ThousandEyes Test Querying
- By Task: Outages → `/v7/tests?type=network-outage`.
- Protocols: Match app (TCP for prod-like; ICMP fallback).
- Cadence: Business hrs=1min, off-peak=15min.
- Assertions: HTTP 200 default; add regex for content.