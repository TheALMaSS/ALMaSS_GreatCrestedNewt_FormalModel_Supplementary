# Reconciliation decision log

## D01 — Dormancy-temperature window

- Decision: retain the C++ interpretation of 22.5 as the sum of five daily
  mean temperatures, equivalent to a mean of 4.5 °C.
- Manuscript action: replace the incorrect five-day-mean description.
- C++ action: retain the sum calculation and make equality consistently active
  in development, movement and overwintering transitions.
- Demonstration: `temperature.py` and `temperature_activity.csv`.

## D02 — Larval metamorphosis boundary

- Decision: the default mechanism should metamorphose a surviving larva after
  84 larval days when it reaches 42.3 mm.
- C++ action: replace strict size and time comparisons with inclusive
  comparisons. This removes dependence on floating-point overshoot while
  retaining the existing day-84 default result.
- Demonstration: `larval_development.py` and `larval_outcomes.csv`.

## D03 — Post-breeding pond emergence

- Decision: the cumulative expected fraction departed by post-breeding day `d`
  is `d/30`, capped at one. For individuals still present, the equivalent
  conditional daily probability is `1/(31-d)`. All remaining individuals leave
  on day 30.
- C++ action: reverse the erroneous stay/depart branch in both the shared adult
  and female habitat-evaluation methods.
- Demonstration: `emergence.py` and `post_breeding_emergence.csv`.

## D04 — Egg-development function and hatching boundary

- Decision: retain and state the exact C++ transformation. For daily mean
  temperature `T` and `r = round(T)`, the increment is `T * r^0.534` for
  rounded temperatures 2–29 and zero otherwise.
- Boundary decision: hatch when accumulated development reaches or exceeds
  900, rather than waiting for a numerical overshoot.
- Demonstration: `egg_development.py` and `egg_development.csv`.

## D05 — Juvenile length and maturation

- Decision: preserve the existing stage-specific juvenile start length of
  42.0 mm rather than carrying forward the 42.3 mm larval length.
- Boundary decision: mature when length reaches or exceeds 63.9 mm.
- Consequence: at 0.047827 mm per active day, the default requires 458 active
  growth days; cold days add calendar time but not growth.
- Demonstration: `juvenile_development.py` and `juvenile_maturation.csv`.

## D06 — Breeding-season interval

- Decision: the breeding calendar window is start-inclusive and end-exclusive:
  1 March is in season and 1 June is out of season under the defaults.
- Demonstration: `seasonal_activity.py` and `seasonal_activity.csv`.

## D07 — Temperature gates migration and breeding

- Decision: the five-day cumulative-temperature rule applies to all active
  behaviour, including adult migration and female breeding.
- C++ action: cold migrants and breeding females enter `Overwinter`; migration
  now cascades into the normal daily state update so migration days are aged
  and tested for mortality rather than bypassing those processes.
- Residual issue for the pesticide block: a female that reaches a pond during
  migration proceeds directly to breeding, so that arrival day does not pass
  through the terrestrial pesticide-update method.
- Demonstration: `seasonal_activity.py` and `seasonal_activity.csv`.

## D08 — Ordered female breeding update

- Decision: mate detection occupies one daily breeding update, so a newly
  mated female can begin laying on the following active breeding day.
- Specification action: make this update ordering explicit in Section 4.6.
- Demonstration: `reproduction.py` and `female_reproduction.csv`.

## D09 — Seasonal egg-quota boundary

- Decision: the seasonal quota is a true maximum. If the normal daily batch is
  larger than the remaining allowance, the final batch is reduced accordingly.
- C++ action: cap the number of eggs created and added to the tally at the
  remaining seasonal allowance.
- Demonstration: `reproduction.py` and `female_reproduction.csv`.

## D10 — Reproductively inhibited female behaviour remains open

- Confirmed behaviour: an inhibited female lays no eggs and her mating flag is
  cleared, but because her egg tally remains below quota she can re-enter
  breeding behaviour while the season remains open.
- Decision: retain this behaviour provisionally. Whether she should leave the
  pond or cease breeding for the year depends on the intended chronic-effect
  biology and will be resolved in the pesticide block.

## D10 resolution — Reproductive inhibition

- The provisional text above is superseded. An inhibited female remains in
  breeding state until the season closes, retains her mating state and produces
  no eggs. The Python demonstration and C++ now match this rule.

## D11 — Larval food

- Daily demand scales with larval length, not total age. Exactly sufficient
  food is consumed; insufficient food remains unchanged and the larva dies.

## D12 — Weather mortality

- June-February rainfall is bounded to 200-650 mm and the December-February
  mean of daily minima to -2-4 C. Annual survival curves are converted to daily
  survival, averaged, and varied by +/-10%; juveniles add 0.001 daily mortality.

## D13 — Pesticide burden

- One continuous burden is retained across life stages. Daily terrestrial
  exposure is summed across all loaded eCAG pesticide slots. Threshold equality
  has no effect; a draw above survival probability produces the pathway effect.

## D14 — Movement and migration

- Routine movement samples zero through the configured maximum inclusively;
  road mortality is capped at one; migration minimises toroidal distance.

## D15 — Pond generation

- Existing ponds are retained. Freshwater polygons at or below
  MAP_MAXPONDSIZE become ponds; the 5,000 m2 default is disabled by zero.
