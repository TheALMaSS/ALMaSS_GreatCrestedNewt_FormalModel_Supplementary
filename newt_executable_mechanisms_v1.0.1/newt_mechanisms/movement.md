# Movement, roads and pond selection

## Question and rules

Routine movement samples an integer from zero through the configured maximum, including both endpoints. Road death probability is `min(1, base_probability * road_multiplier)`. Migration selects the known pond with the smallest squared distance on a toroidal landscape.

## Parameters

| Parameter | Example value | Role |
|---|---:|---|
| Maximum steps | 20 | Inclusive upper movement limit |
| Base road probability | 0.05 | Per-crossing risk before multiplier |
| Road multipliers | 1 and 2 | Small- and large-road examples |
| Landscape extent | 10 × 10 | Toroidal target-selection example |

## Tests and response output

Tests require a draw of 0.999 to return 20 steps, select pond `(9,0)` rather than `(3,0)` from `(0,0)` on a 10 × 10 torus, and cap road risk at one. `outputs/movement_rules.csv` reports draws, step counts and road risks. `outputs/migration_targets.csv` reports pond coordinates, distances and selection.

## Acceptance criteria

The maximum step count must be reachable; no road probability may exceed one; target choice must use wrapped rather than planar distance. These tests do not reproduce a movement trajectory or habitat-dependent movement decisions.

## Correspondence

Formal Model Section 4.5; C++ newt movement methods and `Newt_Adult::st_Migrate`.
