# Meraki Pagination Guide
- Headers: Parse `Link: <url>; rel="next"` for loops.
- Params: `perPage=50&startingAfter={last_id}`.
- Best: Batch in parallel (e.g., 5 threads) but respect 10 QPS.
- Pitfall: Time-based paging for events—use `t0`/`t1` UTC.