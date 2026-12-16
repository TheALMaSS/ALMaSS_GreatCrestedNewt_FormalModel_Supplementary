# Pond generation

## Question and rule

Landscape preprocessing retains existing ponds. A freshwater polygon becomes a pond when its area is at most `MAP_MAXPONDSIZE` and that parameter is greater than zero. Setting the parameter to zero disables freshwater conversion without removing existing ponds.

## Parameters

| Parameter | Example value | Unit | Role |
|---|---:|---|---|
| `MAP_MAXPONDSIZE` | 5,000 | m² | Inclusive conversion threshold |
| Element type | pond/freshwater/other | category | Restricts conversion |
| Polygon area | scenario input | m² | Compared with threshold |

## Tests and response output

Tests evaluate freshwater areas of 4,999, 5,000 and 5,001 m² and then set the threshold to zero for freshwater and an existing pond. `outputs/pond_generation.csv` reports element type, area, threshold and resulting pond status.

## Acceptance criteria

Freshwater at exactly 5,000 m² must convert, 5,001 m² must not, zero must disable conversion, and an existing pond must remain a pond. This tests classification only; it does not assess whether the landscape contains a realistic pond network.

## Correspondence

Formal Model Section 3 and Supplementary Table S1; C++ `Landscape.cpp` pond preprocessing.
