# Meraki Rate Limits
- Org: 10/sec, 86k/day.
- IP: 100/sec global.
- Handle 429: `time.sleep(int(headers['Retry-After']))`.
- Scale: Use SDK for auto-backoff; monitor via `/organizations/{orgId}/apiUsage`.