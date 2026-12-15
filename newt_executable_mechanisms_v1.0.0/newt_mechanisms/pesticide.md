# Pesticide burden and effects

## Question and rules

Daily burden is `previous_burden * retention + sum(exposure_slots)`. All dynamically loaded eCAG slots are included. Juveniles and adults receive no new terrestrial dose while in a pond, although retained burden remains. An effect requires burden strictly above the applicable threshold and a random draw strictly above survival probability. Juveniles and adults have two mutually exclusive effect pathways. On a day when the landscape reports overspray at the individual's location and the individual is on land, only the overspray threshold and survival probability are tested; on every other day only the environmental-concentration values are tested. Eggs and larvae are in water and cannot be oversprayed, so `aquatic_update` provides the pond pathway alone.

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

Nine tests examine aggregation, retention order, strict threshold equality, absence of new pond dose, pathway selection in both directions, the identity of the juvenile and adult rules, suppression of overspray in a pond, and the single pond pathway for eggs and larvae. `outputs/pesticide_body_burden.csv` reports previous burden, retention, summed slots, updated burden, threshold, survival, draw and effect for three fixed scenarios. `outputs/pesticide_pathways.csv` reports the selected pathway and effect for each stage and overspray state.

## Acceptance criteria

All slots must be summed after retention is applied; threshold equality must produce no effect; no terrestrial exposure may be added in a pond; exactly one effect pathway must be tested each day, overspray only on land on a reported overspray day; juveniles and adults must follow the same rule. The tests establish exposure bookkeeping and decision logic, not toxicological calibration or environmental fate.

## Correspondence

Formal Model Sections 4.8.1-4.8.3; `Newt_Juvenile::InternalPesticideHandlingAndResponse` and `Newt_Adult::UpdateAdultPesticide` in the C++ implementation.
