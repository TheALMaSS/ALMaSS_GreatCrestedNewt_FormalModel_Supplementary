# Mortality

## Question and rules

This module separates three mortality calculations. Fixed stage survival after `d` days is `(1-p)^d`. Weather mortality bounds rainfall to 200–650 mm and winter minimum temperature to −2–4 °C, converts the two annual survival relationships to daily survival, averages them, and applies the factor `0.9 + 0.2U`. Juvenile daily mortality is adult mortality plus 0.001. Lifespan death occurs only when free-living age strictly exceeds 5,110 days.

## Parameters

| Parameter | Value | Role |
|---|---:|---|
| Egg daily mortality | 0.048 | Stage background risk |
| Larval daily mortality | 0.015 | Stage background risk |
| Rainfall slope | 0.0016 | Annual rainfall-survival response |
| Temperature slope | 0.10 | Annual winter-temperature response |
| Juvenile increment | 0.001 day⁻¹ | Added mortality |
| Free-living lifespan | 5,110 days | Strict upper boundary |

## Tests and response output

Tests cover stage survival, both weather bounds, the juvenile increment and the strict lifespan boundary. `outputs/stage_background_survival.csv` gives egg and larval survival over 28 and 84 days. `outputs/weather_mortality.csv` reports raw and bounded covariates, fixed stochastic draw, and adult and juvenile daily mortality.

## Acceptance criteria

All equations must match within numerical tolerance. Inputs outside the weather range must be clamped, juvenile mortality must exceed adult mortality by exactly 0.001, and age equal to the lifespan must survive. These tests do not evaluate observed survival or combined causes of death.

## Correspondence

Formal Model Section 4.7; C++ egg/larval states, `Newt_Population_Manager::SetMortalityChance` and `Newt_Adult::AgeMortTest`.
