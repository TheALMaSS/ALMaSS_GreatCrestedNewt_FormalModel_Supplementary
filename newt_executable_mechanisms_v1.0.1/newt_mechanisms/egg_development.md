# Egg development

## Question and rule

If `r = round(T)` for daily mean temperature `T`, development increases by `T * r^0.534` when `2 <= r <= 29`, and by zero otherwise. Hatching occurs on the first day cumulative development is at least 900.

## Parameters

| Parameter | Default | Unit | Role |
|---|---:|---|---|
| Development total | 900 | effective degree-days | Inclusive hatch threshold |
| Exponent | 0.534 | dimensionless | Thermal response |
| Rounded-temperature range | 2–29 | °C | Range allowing development |

## Tests and response output

Tests verify the transformation at 20 °C, discontinuities at 1.5 and 29.5 °C, and hatching when the target is reached. `outputs/egg_development.csv` reports temperature, daily increment, outcome, hatch day and cumulative development for nine constant-temperature scenarios.

## Acceptance criteria

Temperatures rounding outside 2–29 must add zero; values inside must match the equation; equality with the development target must hatch. Egg mortality and variable temperature sequences are outside this isolated test.

## Correspondence

Formal Model Section 4.2; C++ `Newt_Egg::st_Develop`.
