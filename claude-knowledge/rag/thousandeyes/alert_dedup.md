# ThousandEyes Alert Management
- Rules: Reusable; assign via `/v7/alert-rules/{id}/tests`.
- Suppression: One-time/recurring windows for maintenance.
- QDB: Auto-adjusts thresholds (e.g., latency > p95 + 3*IQR).
- Volume: Limit notifications to severity>INFO; integrate with Splunk for correlation.