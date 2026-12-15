# Newt Formal Model: executable mechanism demonstrations

This package accompanies the Formal Model description of the ALMaSS great
crested newt (*Triturus cristatus*) model. It makes the principal formal rules
executable under controlled inputs. It is not a reimplementation or empirical
validation of the complete spatial ALMaSS model.

Version 1.0.1 covers temperature activity; egg, larval and juvenile
development; larval food limitation; breeding, emergence and reproduction;
background, weather and lifespan mortality; pesticide retention, aggregate
eCAG-slot exposure, terrestrial and aquatic effect pathways; spatial movement, road risk and toroidal pond
selection; and freshwater-to-pond conversion.

`NEWT_STARTNUMBER = N` creates N males and N females (2N initial adults), with
each pair assigned to a randomly selected pond. This convention is documented
but is not treated as a dynamic biological mechanism.

The manuscript is the scientific specification. `supplementary_parameters.csv` is Supplementary Table S1 of the manuscript;
`traceability.csv` maps each
demonstration to the manuscript and C++; `decision_log.md` records the
reconciliation decisions. Fixed examples are stored in `outputs/`.

Version 1.0.1 accompanies the revised manuscript. It generalises the terrestrial
pesticide demonstration from juveniles to both terrestrial stages, adds the
mutually exclusive pathway rule and the pond-only pathway for eggs and larvae,
and records two corrections made to the C++ implementation during revision (see
`traceability.csv`).

`TESTING_AND_ACCEPTANCE.md` defines what the mechanism tests establish and
what remains for integration testing, calibration and validation. The
Markdown file beside each mechanism documents its parameters, controlled
cases, response output and acceptance criteria.

## Reproduce

```bash
python -m unittest discover -s tests -v
python examples/generate_outputs.py
```

All calculations use only the Python standard library.
