# Phase 1 columns

The subset of BTS columns we actually pull for Phase 1 — the working feature set,
distilled from the full menu in `bts-columns.md` per the feature strategy in `plan.md`.
Governing rule: **only columns knowable *before* the flight departs** may be features.

Column names below are the **exact headers in the CSV download** (BTS snake_case, e.g.
`ARR_DELAY_NEW`), which differ from the display names in the BTS picker / `bts-columns.md`
(e.g. `ArrDelayMinutes`). Use these CSV names in `feature_engineering.py`.

**Picker → CSV name gotchas** (check the *left* name in the BTS picker, get the *right* name in the file):
- `Operating_Airline` → `OP_UNIQUE_CARRIER` (the "Unique Carrier Code" — the carrier, e.g. AA/DL/UA)
- `ArrDelayMinutes` → `ARR_DELAY_NEW` (early = 0). **Not** `ArrDelay` → `ARR_DELAY`, which is signed.
- `ArrDel15` → `ARR_DEL15`
- `FlightDate` → `FL_DATE`

## Features (pre-flight, safe)
| CSV column | Description | Role |
|---|---|---|
| YEAR | Year | long-term trend |
| MONTH | Month (1–12) | seasonality |
| DAY_OF_WEEK | Day of week (1–7) | weekday pattern |
| CRS_DEP_TIME | Scheduled departure time (local, hhmm) | time of day |
| DEP_TIME_BLK | Scheduled departure time block (hourly) | time of day (binned) |
| CRS_ARR_TIME | Scheduled arrival time (local, hhmm) | time of day |
| ARR_TIME_BLK | Scheduled arrival time block (hourly) | time of day (binned) |
| OP_UNIQUE_CARRIER | Operating carrier code | carrier punctuality baseline |
| ORIGIN | Origin airport code | hub congestion baked in |
| DEST | Destination airport code | hub congestion baked in |
| DISTANCE | Distance between airports, miles | route length |
| DISTANCE_GROUP | Distance interval (250-mile bins) | route length (binned) |
| CRS_ELAPSED_TIME | Scheduled elapsed time, minutes | route length |

> `FL_DATE` (flight date) is not pulled yet — it's needed later for the derived congestion
> features, so **re-download with it checked before building them.**

**Derived (computed, not pulled):**
| Column | Description |
|---|---|
| OriginDepVolume | Count of other flights scheduled at the origin in the same hourly block that date |
| DestArrVolume | Count of other flights scheduled at the dest in the same hourly block that date |

Both are leak-free (built from scheduled fields only). Kept behind a toggle and measured —
the categoricals already encode *average* congestion; these add only *day-specific deviation*.

## Labels (target side only — never features)
| CSV column | Description | Target |
|---|---|---|
| ARR_DEL15 | Arrival delay ≥ 15 min indicator (1=yes) | classification |
| ARR_DELAY_NEW | Arrival delay, minutes (early = 0) | regression (stretch) |

## Row-filter flags (pulled to drop rows, not used as features)
| CSV column | Description |
|---|---|
| CANCELLED | Cancelled indicator (1=yes) — drop these rows (labels NULL) |
| DIVERTED | Diverted indicator (1=yes) — drop these rows (labels NULL) |

## Not pulled
Everything else in the CSV. In particular:
- **Leakage** — actual times/delays (`DEP_TIME`, `ARR_TIME`, `DEP_DELAY`, `ARR_DELAY`,
  `DEP_DELAY_NEW`, `DEP_DEL15`), `TAXI_OUT`/`TAXI_IN`, `WHEELS_OFF`/`WHEELS_ON`, `AIR_TIME`,
  `ACTUAL_ELAPSED_TIME`, the five cause-of-delay columns, all `DIV_*`.
- **Redundant/administrative** — `*_AIRPORT_ID`/`*_AIRPORT_SEQ_ID`/`*_CITY_MARKET_ID`/`*_WAC`/
  `*_STATE_FIPS` ID variants (keep plain `ORIGIN`/`DEST`), marketing-carrier duplicates,
  `TAIL_NUM`, `DUP`, `FLIGHTS`.
