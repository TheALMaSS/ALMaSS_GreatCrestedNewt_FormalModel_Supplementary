# Pesticide exposure, burden and effects

## Question and rules

The body burden is held per pesticide, as in `TAnimalToxicity::m_pest_amount_vec`. Each day the
previous burden is eliminated first, every slot multiplied by the stage's retention factor, and
the active exposure routes then add to it.

Terrestrial stages have two routes. Contact scales the per-pesticide residue at the individual's
location by the body surface in contact and the absorbed fraction. Overspray applies on a day when
a product is applied at that location: the dose actually applied is scaled by the body surface
presented and the absorbed fraction, and the individual is hit only if a draw falls below the
overspray chance. A juvenile or adult in a pond takes up nothing by either route, although its
retained burden is still eliminated and can still cause an effect. Eggs and larvae are in water and
cannot be oversprayed, so `aquatic_update` provides the pond route alone; a pond element holds one
aggregate residue summed over all slots, so that route is not compound-resolved and the whole
amount enters the first slot.

The route decides how much pesticide enters the newt, not how it responds. Each stage has one
threshold and one survival probability, applied to the total burden whatever route delivered it. An
effect requires a burden strictly above the threshold and a random draw strictly above the survival
probability.

## Parameters

| Parameter | Source | Role |
|---|---|---|
| Retention | configured scenario | Fraction of prior burden retained each day |
| Surface residue slots | landscape pesticide engine | Residue available for contact uptake |
| Applied-today slots | landscape pesticide engine | Dose applied at this location today |
| Contact body surface, absorption rate | toxicity configuration | Contact route; both default to 0.0 |
| Overspray body surface, chance, absorption rate | toxicity configuration | Overspray route; all default to 0.0 |
| Threshold, survival probability | toxicity configuration | Single effect rule per stage |
| Random draws | fixed in tests | Reproducible overspray hit and effect decisions |

The exposure parameters default to zero, which switches both terrestrial routes off. No amphibian
data are available to parameterise them, and a zero default makes that explicit rather than
implying values that do not exist. No universal biological defaults are imposed for thresholds,
survival or retention either, because they depend on the configured pesticide scenario.

## Tests and response output

Thirteen tests examine slot aggregation, elimination across every slot, strict threshold equality,
contact scaling, the zero defaults, overspray delivering a dose rather than a second threshold, the
overspray chance missing an individual, both routes adding to the same burden, the single threshold
applying whatever route delivered it, the absence of terrestrial uptake in a pond, retained burden
still causing an effect there, the single pond route for aquatic stages, and the pond route not
being compound-resolved. `outputs/pesticide_body_burden.csv` reports previous burden, retention,
available residue, exposure parameters, the routes that contributed, the updated burden and the
effect for four scenarios, the first using the zero defaults. `outputs/pesticide_pathways.csv`
reports routes and effect for each stage and application state.

## Acceptance criteria

Elimination must precede uptake and apply to every slot; threshold equality must produce no effect;
no terrestrial uptake may occur in a pond, while retained burden must remain capable of causing one;
the exposure parameters must default to zero so that neither terrestrial route contributes until it
is parameterised; a given total burden must produce the same effect decision whichever route
delivered it; juveniles and adults must follow the same rule with their own parameters. The tests
establish exposure bookkeeping and decision logic, not toxicological calibration or environmental
fate.

## Correspondence

Formal Model Sections 4.8.1-4.8.3; `Newt_Juvenile::UpdateJuvenilePesticide`,
`Newt_Juvenile::OnFarmEvent`, `Newt_Adult::UpdateAdultPesticide`, `Newt_Adult::OnFarmEvent` and
`Newt_Egg`/`Newt_Larva::st_Develop` in the C++ implementation, which call the shared
`TAnimalToxicity` routines `doDecay`, `doContact` and `doOverspray`.
