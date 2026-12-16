# Larval food

## Question and rule

Daily demand is `length_mm * coefficient`. If available pond food is at least the demand, the larva survives and demand is removed. If food is insufficient, the larva dies and the shared food pool is unchanged. Between consumption events, food follows `N(t+1) = N + Nr(1-N/K)`.

## Parameters

| Parameter | Example/default | Role |
|---|---:|---|
| Demand coefficient | 0.01 | Converts length to daily demand |
| Growth rate `r` | 0.1 in output | Logistic renewal rate |
| Carrying capacity `K` | 100 in output | Resource ceiling |

## Tests and response output

Tests verify scaling at 42.3 mm, survival with exactly 0.423 food units, no removal when only 0.4 is available, and renewal from 50 to 52.5. `outputs/larval_food.csv` reports length, food before, demand, survival and food after.

## Acceptance criteria

Demand must scale with length; equality must count as sufficient; insufficient food must remain unchanged; renewal must match the equation. The units and calibrated values of pond food remain properties of the full model.

## Correspondence

Formal Model Section 4.2; C++ `Newt_Larva::st_Develop` and `Pond::CalcLarvalFood`.
