# Pesticide burden and effects

## Question and rules

Daily burden is `previous_burden * retention + sum(exposure_slots)`. All dynamically loaded eCAG slots are included. Juveniles receive no new terrestrial dose while in a pond, although retained burden remains. An effect requires burden strictly above the applicable threshold and a random draw strictly above survival probability. Overspray, when present, selects the overspray threshold and survival pathway.

## Parameters

| Parameter | Source | Role |
|---|---|---|
| Retention | configured scenario | Fraction of prior burden retained |
| Exposure slots | landscape pesticide engine | Aggregate current dose |
| Environmental threshold/survival | toxicity configuration | Indirect/contact pathway |
| Overspray threshold/survival | toxicity configuration | Overspray pathway |
| Random draw | fixed in tests | Reproducible effect decision |

No universal biological defaults are imposed in this demonstration because thresholds, survival and retention depend on the configured pesticide scenario.

## Tests and response output

Five tests examine aggregation, retention order, strict threshold equality, absence of new pond dose and overspray precedence. `outputs/pesticide_body_burden.csv` reports previous burden, retention, summed slots, updated burden, threshold, survival, draw and effect for three fixed scenarios.

## Acceptance criteria

All slots must be summed after retention is applied; threshold equality must produce no effect; no terrestrial exposure may be added in a pond; overspray must take precedence. The tests establish exposure bookkeeping and decision logic, not toxicological calibration or environmental fate.

## Correspondence

Formal Model Section 4.8; C++ newt pesticide methods inherited through `TAnimal_Toxicity`.
