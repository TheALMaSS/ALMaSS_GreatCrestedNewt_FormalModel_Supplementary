# Post-breeding pond emergence

## Question and rule

Adults remaining in the pond leave over 30 days. On day `d`, the conditional departure probability is `1/(31-d)`, giving a linear cumulative departure and certain departure on day 30.

## Parameters

| Parameter | Default | Unit |
|---|---:|---|
| Emergence period | 30 | days |
| Day since breeding end | 1–30 | day |

## Tests and response output

Tests require the daily conditional probability to increase from `1/30` to 1 and the expected cumulative departed fraction to equal `d/30`. `outputs/post_breeding_emergence.csv` reports day, daily probability, cumulative departed and remaining fraction.

## Acceptance criteria

Probabilities and cumulative departure must be non-decreasing, cumulative departure must equal `d/30` within floating-point tolerance, and no animals may remain after day 30. This is an expected cohort curve, not a stochastic population replicate.

## Correspondence

Formal Model Section 4.5; C++ adult habitat-evaluation logic.
