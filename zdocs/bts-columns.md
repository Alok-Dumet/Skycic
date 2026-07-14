# BTS On-Time Performance — available columns

Every column selectable from the BTS TranStats "Reporting Carrier On-Time Performance"
table, grouped by the categories BTS uses. This is the full menu we choose from when
pulling data — not the final feature set.

## Time Period
| Column | Description |
|---|---|
| Year | Year |
| Quarter | Quarter (1–4) |
| Month | Month |
| DayofMonth | Day of month |
| DayOfWeek | Day of week |
| FlightDate | Flight date (yyyymmdd) |

## Airline
| Column | Description |
|---|---|
| Marketing_Airline_Network | Unique marketing carrier code (numeric suffix for reused codes) |
| Operated_or_Branded_Code_Share_Partners | Reporting carrier operated / branded code-share partners |
| DOT_ID_Marketing_Airline | US DOT unique airline ID (marketing) |
| IATA_Code_Marketing_Airline | IATA carrier code (marketing; not always unique) |
| Flight_Number_Marketing_Airline | Flight number (marketing) |
| Originally_Scheduled_Code_Share_Airline | Unique scheduled operating carrier code |
| DOT_ID_Originally_Scheduled_Code_Share_Airline | US DOT unique airline ID (orig. scheduled code-share) |
| IATA_Code_Originally_Scheduled_Code_Share_Airline | IATA code (orig. scheduled code-share) |
| Flight_Num_Originally_Scheduled_Code_Share_Airline | Flight number (orig. scheduled code-share) |
| Operating_Airline | Unique operating carrier code |
| DOT_ID_Operating_Airline | US DOT unique airline ID (operating) |
| IATA_Code_Operating_Airline | IATA carrier code (operating) |
| Tail_Number | Aircraft tail number |
| Flight_Number_Operating_Airline | Flight number (operating) |

## Origin
| Column | Description |
|---|---|
| OriginAirportID | US DOT unique airport ID (stable across years) |
| OriginAirportSeqID | Unique airport ID at a point in time |
| OriginCityMarketID | City market ID (consolidates airports serving one market) |
| Origin | Origin airport code |
| OriginCityName | Origin city name |
| OriginState | Origin state code |
| OriginStateFips | Origin state FIPS |
| OriginStateName | Origin state name |
| OriginWac | Origin world area code |

## Destination
| Column | Description |
|---|---|
| DestAirportID | US DOT unique airport ID (stable across years) |
| DestAirportSeqID | Unique airport ID at a point in time |
| DestCityMarketID | City market ID |
| Dest | Destination airport code |
| DestCityName | Destination city name |
| DestState | Destination state code |
| DestStateFips | Destination state FIPS |
| DestStateName | Destination state name |
| DestWac | Destination world area code |

## Departure Performance
| Column | Description |
|---|---|
| CRSDepTime | Scheduled departure time (local, hhmm) |
| DepTime | Actual departure time (local, hhmm) |
| DepDelay | Scheduled − actual departure, minutes (early = negative) |
| DepDelayMinutes | Departure delay, minutes (early = 0) |
| DepDel15 | Departure delay ≥ 15 min indicator (1=yes) |
| DepartureDelayGroups | Departure delay interval (15-min bins, <-15 to >180) |
| DepTimeBlk | Scheduled departure time block (hourly) |
| TaxiOut | Taxi-out time, minutes |
| WheelsOff | Wheels-off time (local, hhmm) |

## Arrival Performance
| Column | Description |
|---|---|
| WheelsOn | Wheels-on time (local, hhmm) |
| TaxiIn | Taxi-in time, minutes |
| CRSArrTime | Scheduled arrival time (local, hhmm) |
| ArrTime | Actual arrival time (local, hhmm) |
| ArrDelay | Scheduled − actual arrival, minutes (early = negative) |
| ArrDelayMinutes | Arrival delay, minutes (early = 0) |
| ArrDel15 | Arrival delay ≥ 15 min indicator (1=yes) |
| ArrivalDelayGroups | Arrival delay interval (15-min bins, <-15 to >180) |
| ArrTimeBlk | Scheduled arrival time block (hourly) |

## Cancellations and Diversions
| Column | Description |
|---|---|
| Cancelled | Cancelled indicator (1=yes) |
| CancellationCode | Reason for cancellation |
| Diverted | Diverted indicator (1=yes) |
| Duplicate | Duplicate flag (Y if swapped per Form-3A) |

## Flight Summaries
| Column | Description |
|---|---|
| CRSElapsedTime | Scheduled elapsed time, minutes |
| ActualElapsedTime | Actual elapsed time, minutes |
| AirTime | Airborne time, minutes |
| Flights | Number of flights |
| Distance | Distance between airports, miles |
| DistanceGroup | Distance interval (250-mile bins) |

## Cause of Delay (data starts 6/2003)
| Column | Description |
|---|---|
| CarrierDelay | Carrier delay, minutes |
| WeatherDelay | Weather delay, minutes |
| NASDelay | National Air System delay, minutes |
| SecurityDelay | Security delay, minutes |
| LateAircraftDelay | Late aircraft delay, minutes |

## Gate Return Info at Origin (data starts 10/2008)
| Column | Description |
|---|---|
| FirstDepTime | First gate departure time at origin |
| TotalAddGTime | Total ground time away from gate (gate return / cancelled) |
| LongestAddGTime | Longest time away from gate (gate return / cancelled) |

## Diverted Airport Information (data starts 10/2008)
| Column | Description |
|---|---|
| DivAirportLandings | Number of diverted airport landings |
| DivReachedDest | Diverted flight reached scheduled destination (1=yes) |
| DivActualElapsedTime | Elapsed time of diverted flight reaching dest, minutes |
| DivArrDelay | Arrival delay for diverted flight reaching dest, minutes |
| DivDistance | Distance between scheduled dest and final diverted airport, miles |
| Div1Airport … Div5Airport | Diverted airport code (1–5) |
| Div1AirportID … Div5AirportID | Diverted airport ID (1–5) |
| Div1AirportSeqID … Div5AirportSeqID | Diverted airport sequence ID (1–5) |
| Div1WheelsOn … Div5WheelsOn | Wheels-on time at diverted airport (1–5) |
| Div1TotalGTime … Div5TotalGTime | Total ground time at diverted airport (1–5) |
| Div1LongestGTime … Div5LongestGTime | Longest ground time at diverted airport (1–5) |
| Div1WheelsOff … Div5WheelsOff | Wheels-off time at diverted airport (1–5) |
| Div1TailNum … Div5TailNum | Tail number at diverted airport (1–5) |
