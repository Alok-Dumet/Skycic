# Rate Limits & Credits

## Time limitations

**Anonymous (unauthenticated, bucketed by IP):**
- Only the most recent state vectors — the `time` parameter is ignored.
- Time resolution: 10 s → `now - (now mod 10)`.

**Authenticated:**
- State vectors up to 1 hour in the past. Requests with `t < now - 3600`
  return `400 Bad Request`.
- Time resolution: 5 s → `t - (t mod 5)`.

> State vectors from your own receivers (`/states/own`) cost no credits and have
> no time restriction.

## Credits

Every endpoint consumes credits except `/states/own`. Credits live in **three
independent buckets** — `/states/*`, `/tracks/*`, `/flights/*`. Spending in one
does not touch the others.

### Quotas by tier (per bucket)

| Tier                              | Credits | Refill |
|-----------------------------------|---------|--------|
| Anonymous                         | 400     | Daily  |
| Standard user                     | 4,000   | Daily  |
| Active feeder (≥30% uptime/month) | 8,000   | Daily  |
| Licensed user                     | 14,400  | Hourly |

> Feeder status is recalculated every 2 h; tier upgrades apply after ~50
> requests. Confirm the 8,000 allowance by checking `X-Rate-Limit-Remaining`
> exceeds 4,000 at the start of a day.

### Credit cost — `/states/all`

Cost scales with bounding-box area (sq° = latitude range × longitude range):

| Bounding box area        | Credits |
|--------------------------|---------|
| ≤ 25 sq° or serial-only  | 1       |
| 25 – 100 sq°             | 2       |
| 100 – 400 sq°            | 3       |
| > 400 sq° or **global**  | 4       |

A no-`bbox` call (`get_states()`) is **global → 4 credits**.

### Credit cost — `/flights/*` and `/tracks/*`

By day-partitions (calendar-day boundaries the time range crosses):

| Partitions    | Credits |
|---------------|---------|
| Live / < 24 h | 4       |
| 1 – 2         | 30      |
| 3 – 10        | 60 × N  |
| 11 – 15       | 120 × N |
| 16 – 20       | 240 × N |
| 21 – 25       | 480 × N |
| > 25          | 960 × N |

## Response headers

- `X-Rate-Limit-Remaining` — remaining balance while credits are available.
- On exhaustion: `429 Too Many Requests` +
  `X-Rate-Limit-Retry-After-Seconds` telling you how long to wait.

## Client-side gate

Independent of the server: the Python client refuses to issue `get_states`
calls faster than **1 per 10 s** anonymous / **1 per 5 s** authenticated,
returning `None` instead (see [05-client-behavior.md](05-client-behavior.md)).
