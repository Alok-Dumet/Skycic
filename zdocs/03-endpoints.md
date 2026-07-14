# Endpoints

Each `OpenSkyApi` method wraps one REST endpoint. All return `None` on failure
(non-200) unless noted. Timestamps are Unix seconds (UTC).

## State vectors

### `get_states(time_secs=0, icao24=None, bbox=())` → `OpenSkyStates | None`
REST: `GET /states/all`. Live airspace snapshot.
- `time_secs` — `0` = most recent. Anonymous ignores it; authed allows up to 1 h back.
- `icao24` — single hex string or list, to filter specific aircraft.
- `bbox` — `(min_lat, max_lat, min_lon, max_lon)` in WGS-84 degrees. Empty = global.
  Latitude validated to [-90, 90], longitude to [-180, 180]; a non-empty tuple
  that isn't length 4 raises `ValueError`.
- Cost depends on bbox area (see [02-rate-limits.md](02-rate-limits.md)).

### `get_my_states(time_secs=0, icao24=None, serials=None)` → `OpenSkyStates | None`
REST: `GET /states/own`. Your own receivers — **no credit cost, no time limit**.
- Requires auth; raises `Exception` if no credentials.
- `serials` — single int or list, to filter by receiver.

## Flights (batch-processed nightly; only previous-day-or-earlier data)

### `get_flights_from_interval(begin, end)` → `list[FlightData] | None`
REST: `GET /flights/all`. Interval **must be ≤ 2 hours**. `begin < end` required.
404 (no flights) → returns `[]`.

### `get_flights_by_aircraft(icao24, begin, end)` → `list[FlightData] | None`
REST: `GET /flights/aircraft`. Interval **must be ≤ 2 days**. `begin < end`.
404 → `[]`.

### `get_arrivals_by_airport(airport, begin, end)` → `list[FlightData] | None`
REST: `GET /flights/arrival`. `airport` = ICAO code. Interval must span **≤ 1
UTC calendar day** (`_count_utc_dates(begin, end) <= 1`). 404 → `[]`.

### `get_departures_by_airport(airport, begin, end)` → `list[FlightData] | None`
REST: `GET /flights/departure`. Same constraints as arrivals. 404 → `[]`.

## Tracks (experimental — may be out of order at any time)

### `get_track_by_aircraft(icao24, t=0)` → `FlightTrack | None`
REST: `GET /tracks/all`. `t=0` = live track. Cannot access tracks more than
**30 days** in the past (raises `ValueError`).

## Interval-constraint summary

| Method                      | Max interval        |
|-----------------------------|---------------------|
| `get_flights_from_interval` | 2 hours             |
| `get_flights_by_aircraft`   | 2 days              |
| `get_arrivals_by_airport`   | 1 UTC calendar day  |
| `get_departures_by_airport` | 1 UTC calendar day  |
| `get_track_by_aircraft`     | ≤ 30 days in past   |
