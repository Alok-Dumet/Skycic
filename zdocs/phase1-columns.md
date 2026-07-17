## Picker → CSV name differences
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

## Derived (computed, not pulled)
| Column | Description |
|---|---|
| OriginDepVolume | Count of other flights scheduled at the origin in the same hourly block that date |
| DestArrVolume | Count of other flights scheduled at the dest in the same hourly block that date |
