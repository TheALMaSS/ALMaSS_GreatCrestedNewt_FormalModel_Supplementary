# Seasonal activity

## Question and rule

This mechanism tests how calendar date, recent temperature and pond occupancy determine adult activity. Breeding is permitted when `start_day <= day_of_year < end_day`. The five-day temperature sum must first reach the activity threshold; a cold adult is dormant even during the breeding season. An active adult breeds in a pond, migrates towards a pond during the breeding season, and otherwise undertakes terrestrial activity.

## Parameters

| Parameter | Example value | Unit | Role |
|---|---:|---|---|
| `start_day` | 60 | day of year | First breeding day, included |
| `end_day` | 152 | day of year | First excluded day |
| Activity threshold | 22.5 | degree-days | Inclusive thermal gate |
| `in_pond` | scenario input | Boolean | Distinguishes breeding from migration |

## Tests and response output

`test_breeding_window_is_start_inclusive_end_exclusive` evaluates days 59, 60, 151 and 152. `test_temperature_gates_migration_and_breeding` compares sums of 22.49 and 22.5 inside and outside a pond. `outputs/seasonal_activity.csv` reports all inputs, the breeding-season flag and assigned activity.

## Acceptance criteria

Day 60 must be included and day 152 excluded. A sum of 22.49 must produce `dormant`; 22.5 must permit `migrate` or `breed` according to pond occupancy. This tests gating and boundaries, not calibration of the dates or threshold.

## Correspondence

Formal Model Section 4.3; C++ adult states and `Newt_Population_Manager::DoFirst`.
