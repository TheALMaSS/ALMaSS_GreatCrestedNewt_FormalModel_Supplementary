# Temperature activity

## Question and rule

This test distinguishes a five-day cumulative temperature from a five-day mean and fixes the threshold comparator. For daily means `T1...T5`, activity occurs when `sum(Ti) >= 22.5` degree-days.

## Parameters

| Parameter | Default | Unit | Role |
|---|---:|---|---|
| Window length | 5 | days | Number of daily means required |
| `threshold_degree_days` | 22.5 | degree-days | Inclusive activity threshold |

## Tests and response output

`test_22_5_is_sum_not_mean` uses five values of 4.5 °C. `test_below_threshold_is_inactive` uses five values of 4.49 °C. `test_requires_five_days` rejects a four-day input. `outputs/temperature_activity.csv` reports the daily mean, five-day sum and Boolean activity response.

## Acceptance criteria

Five days at 4.5 °C must produce 22.5 and `active=True`; five days at 4.49 °C must remain inactive; any window other than five days must raise an error. This establishes the implemented gate, not biological support for its threshold.

## Correspondence

Formal Model Section 4.3; C++ newt activity-state logic.
