# Larval development

## Question and rule

Larval length increases linearly each day. Metamorphosis occurs immediately when the upper size is reached. At the development-time limit, a larva metamorphoses if it has reached the lower size and otherwise dies.

## Parameters

| Parameter | Default | Unit |
|---|---:|---|
| Start size | 1.0 | mm |
| Upper size | 42.3 | mm |
| Lower size | 42.3 | mm |
| Development time | 84 | days |
| Daily growth | `(42.3-1)/84` | mm day⁻¹ |

## Tests and response output

Tests cover default metamorphosis on day 84, death at day 84 under slow growth, and early metamorphosis at a lower upper-size threshold. `outputs/larval_outcomes.csv` reports scenario, outcome, event day and size.

## Acceptance criteria

The default must metamorphose on day 84 at 42.3 mm. An undersized larva must die at the time limit, whereas reaching the upper threshold must trigger metamorphosis immediately. Food, mortality and pesticide effects are intentionally excluded.

## Correspondence

Formal Model Section 4.2; C++ `Newt_Larva::st_Develop`.
