# Splunk Search Optimization
- Early Filter: `sourcetype=access_* status=200` before transforms.
- Metrics: Lower scanCount via job inspector; aim <1M events.
- Dashboards: Tokens for dynamic filters—e.g., `$token$ | search host=$host$`.
- Scale: For large datasets, use data models + accelerated summaries.