# Female reproduction

## Question and rule

Mate detection occupies the first eligible breeding update, so eggs can be laid only on a later day. A mated female lays up to five eggs per day, capped at 100 per season. Reproductive inhibition prevents laying but retains the female in the breeding state. Mating status and egg count reset annually.

## Parameters

| Parameter | Default | Unit |
|---|---:|---|
| Daily batch | 5 | eggs day⁻¹ |
| Seasonal quota | 100 | eggs female⁻¹ season⁻¹ |
| Male present | scenario input | Boolean |
| Reproductively inhibited | false | Boolean |

## Tests and response output

Six tests examine event order, daily laying, capping a final batch of two eggs from a count of 98, prevention of breeding re-entry at quota, reproductive inhibition and annual reset. `outputs/female_reproduction.csv` reports daily action, eggs laid, cumulative eggs and mating state through one deterministic season and reset.

## Acceptance criteria

No eggs may be laid on the mate-detection day; batches must not exceed the remaining quota; a female at quota cannot re-enter breeding; inhibition produces zero eggs without clearing mating; reset clears both state variables.

## Correspondence

Formal Model Section 4.6; C++ `Newt_Female::st_Breed`.
