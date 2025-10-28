# Meraki Best Practices (Expanded RAG Chunk)

## API Handling
1. **Rate Limiting** – 10 calls/sec per org (up from 5 in 2021); burst up to 20 in first sec, then 10 QPS. Monitor `X-RateLimit-Remaining` header. On 429: Sleep per `Retry-After` (1-10 min); use exponential backoff (e.g., 2^attempt sec). Official Python SDK auto-retries—prefer it over raw requests.
2. **Auth & Token Rotation** – Use org-scoped API keys; rotate quarterly via dashboard. Store in env vars/Vault—never hardcode. MSP keys rate-limit per org_id, not key.
3. **Error Handling** – Log 4xx/5xx with context (e.g., orgId). For bursts: Space calls 100ms+ in scripts (e.g., Postman runners).

## Response Size Management
1. **Pagination** – Use RFC5988 Link headers (`next`, `prev`); set `perPage=100` max (default 50). Loop with `startingAfter` (timestamp/ID) for time/ID-based paging. For large orgs (>200 nets): Paginate `/organizations/{orgId}/networks` to avoid timeouts.
2. **Data Retention & Chunking** – API holds 30d; export >30d to S3. Scrub PII (MAC/IP) pre-ingest; validate vs `api_schemas.yaml`.
3. **Large Payloads** – For `/devices` lists: Filter by `tags` or `productType` to <1k items. Use API Analytics Dashboard (new in 2025) to audit usage and trim wasteful calls.

## Task-Specific Pings
- Outages: `/networks/{netId}/health` (loss/latency).
- Clients: `/networks/{netId}/clients` (paginate by timespan).
- Devices: `/organizations/{orgId}/devices/statuses` (status only, not full configs).