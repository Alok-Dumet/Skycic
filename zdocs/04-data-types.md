# Data Types

Return objects built by the client. Each stores its fields in `self.__dict__`,
so `obj.__dict__` gives a clean flat dict of documented field names → primitives
(handy for JSON serialization).

## OpenSkyStates
Returned by `get_states` / `get_my_states`.
- `time: int` — validity time (epoch seconds). All vectors hold for `[time-1, time]`.
- `states: list[StateVector]` — **empty list `[]`** if none received (the client
  normalizes the API's `null` to `[]`, so it's never `None`).

## StateVector
One vehicle's state. Fields (in `keys` order):

| Field | Type | Notes |
|-------|------|-------|
| `icao24` | str | transponder hex address |
| `callsign` | str | may be None |
| `origin_country` | str | inferred from icao24 |
| `time_position` | int | epoch s of last position report; None if none in prior 15 s |
| `last_contact` | int | epoch s of last message received |
| `longitude` | float | WGS-84 deg; None if unknown |
| `latitude` | float | WGS-84 deg; None if unknown |
| `baro_altitude` | float | meters; None if unknown |
| `on_ground` | bool | surface position report |
| `velocity` | float | m/s over ground; None if unknown |
| `true_track` | float | deg clockwise from north (0=N); None if unknown |
| `vertical_rate` | float | m/s; + climb, − descent; None if unknown |
| `sensors` | list[int] | receiver serials; None unless sensor-filtered |
| `geo_altitude` | float | geometric altitude m; None if unknown |
| `squawk` | str | transponder code; None |
| `spi` | bool | special-purpose indicator |
| `position_source` | int | 0=ADS-B, 1=ASTERIX, 2=MLAT, 3=FLARM |
| `category` | int | aircraft category (see below) |

**`category` values:** 0 No info · 1 No ADS-B category · 2 Light (<15500 lb) ·
3 Small (15500–75000) · 4 Large (75000–300000) · 5 High-Vortex Large (e.g. B-757)
· 6 Heavy (>300000) · 7 High Performance (>5g, >400kt) · 8 Rotorcraft ·
9 Glider · 10 Lighter-than-air · 11 Parachutist · 12 Ultralight/hang/paraglider
· 13 Reserved · 14 UAV · 15 Space/trans-atmospheric · 16 Surface–Emergency ·
17 Surface–Service · 18 Point Obstacle · 19 Cluster Obstacle · 20 Line Obstacle.

## FlightData
Returned by the flights endpoints.
`icao24`, `firstSeen` (dep epoch s), `estDepartureAirport` (ICAO, may be null),
`lastSeen` (arr epoch s), `estArrivalAirport` (may be null), `callsign`,
`estDepartureAirportHorizDistance` / `VertDistance` (m),
`estArrivalAirportHorizDistance` / `VertDistance` (m),
`departureAirportCandidatesCount`, `arrivalAirportCandidatesCount`.

## Waypoint
One point in a `FlightTrack.path`.
`time` (epoch s), `latitude`, `longitude`, `baro_altitude` (m), `true_track`
(deg from N), `on_ground` (bool). Lat/lon/alt/track may be null.

## FlightTrack
Returned by `get_track_by_aircraft`.
`icao24`, `startTime`, `endTime` (epoch s), `callsign` (may be null),
`path: list[Waypoint]`.

Waypoint selection rules: first point after departure/entering range; last
before arrival/leaving range; at least one every 15 min in flight; plus one
whenever track changes >2.5°, altitude changes >100 m, or on-ground state flips.
