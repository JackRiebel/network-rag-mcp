# Splunk Best Practices (Expanded RAG Chunk)

## API Handling
1. **Search Dispatch** – POST to `/services/search/jobs` first, then GET `/results`. Add `earliest=-7d@d` to limit range (default alltime = slow). Use `exec_mode=oneshot` for simple queries.
2. **Auth & Token Rotation** – HEC tokens: Rotate >90d via Vault; restart Splunk if compromised. For REST: Session tokens expire 1h—refresh via `/services/auth/login`.
3. **Error Handling** – On timeouts: Use `maxresults=1000`; monitor job inspector for `optimizedSearch` failures.

## Response Size Management
1. **Optimization** – Filter early: `index=netops host=meraki | head 100`. Avoid >7d windows; use `summary indexing` for aggregates. Tokens in dashboards: Update only child searches.
2. **Large Responses** – Set `output_mode=json&count=0` for metadata only. For events: `| fields event_id,severity` to trim. Poor data quality (e.g., bad timestamps) spikes scanCount—fix at ingest.
3. **Data Hygiene** – Use `TIME_PREFIX`/`TIME_FORMAT` for accurate ordering. Offboard unused logs; apps on local SSD, not NFS.

## Task-Specific Pings
- Alerts: `| search index=netops notable=1 | sort - _time`.
- Correlations: `index=meraki sourcetype=thousandeyes | stats avg(latency) by host`.
- Reports: Saved searches → CSV via `| outputcsv` (limit 10k rows).