# Mechanism testing and acceptance

## What is being tested?

The Python package isolates individual rules from the full ALMaSS newt model and evaluates them under controlled inputs. A mechanism test asks whether a stated rule produces the stated response, including its boundary conditions. It does not test a ten-year population simulation, interactions among all model components, or agreement with field observations.

Two forms of evidence are provided. Unit tests evaluate exact propositions, such as whether a five-day temperature sum of 22.5 activates an animal. Reference scenarios apply a small range of inputs and write the responses to CSV, making thresholds and trajectories visible without requiring inspection of the code.

The mechanism document beside each Python module defines the question, parameters, controlled cases, response variables and acceptance criteria. `traceability.csv` links the rule to the Formal Model and C++ implementation.

## What does acceptable mean?

A mechanism is accepted as internally consistent when:

- every associated unit test passes;
- the generated CSV reproduces the documented response, including equality at thresholds and event order;
- rerunning the generator produces identical CSV files; and
- the rule, Python implementation and cited C++ mechanism use the same variables, comparator and event order.

These are specification-conformance criteria. They show that the executable demonstration implements the documented mechanism. They do not establish parameter realism, calibration, predictive accuracy or ecological validity. Those claims require integrated ALMaSS runs and comparison with independent observations.

Floating-point results are compared with numerical tolerance where necessary. Discrete outcomes, event days, state labels and Boolean responses require exact agreement.

## Reproduction

From the package directory, run:

```bash
python -m unittest discover -s tests -v
python examples/generate_outputs.py
```

The first command must report 39 passing tests. The second rewrites the 14 files in `outputs/`; a clean rerun should leave them unchanged.

## Limits

Tests remove mechanisms not needed for the proposition under examination. Larval development, for example, is tested without mortality, food competition or pesticide effects. This separation identifies an incorrect rule but cannot establish correct integration in the complete model. Integration testing, calibration and validation therefore remain separate tasks.
