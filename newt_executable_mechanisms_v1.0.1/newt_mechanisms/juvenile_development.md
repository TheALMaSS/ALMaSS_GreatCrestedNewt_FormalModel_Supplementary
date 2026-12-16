# Juvenile development

## Question and rule

Juveniles grow only when the five-day temperature sum is at least 22.5 degree-days. Length increases by 0.047827 mm per active day from 42.0 mm, and maturation occurs at or above 63.9 mm.

## Parameters

| Parameter | Default | Unit |
|---|---:|---|
| Start length | 42.0 | mm |
| Maturation length | 63.9 | mm |
| Active-day growth | 0.047827 | mm day⁻¹ |
| Activity threshold | 22.5 | degree-days |

## Tests and response output

Tests require maturation after 458 continuously active days and show that 100 cold days delay calendar maturation without changing the number of growth days. `outputs/juvenile_maturation.csv` also reports an alternating-temperature scenario, with outcome, calendar day, active days and length.

## Acceptance criteria

The default trajectory must mature on active day 458. Inactive days add neither growth nor active-day count, and equality at the length threshold permits maturation. Mortality and movement are excluded.

## Correspondence

Formal Model Section 4.2; C++ `Newt_Juvenile::st_Develop`.
