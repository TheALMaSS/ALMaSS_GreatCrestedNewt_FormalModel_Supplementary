# Newt Formal Model: executable mechanism demonstrations

This package accompanies the Formal Model description of the ALMaSS great
crested newt (*Triturus cristatus*) model. It makes the principal formal rules
executable under controlled inputs. It is not a reimplementation or empirical
validation of the complete spatial ALMaSS model.

Version 1.0.1 covers temperature activity; egg, larval and juvenile
development; larval food limitation; breeding, emergence and reproduction;
background, weather and lifespan mortality; per-pesticide body burden with its
terrestrial and aquatic exposure routes and the stage effect rule; spatial
movement, road risk and toroidal pond selection; and freshwater-to-pond
conversion.

`NEWT_STARTNUMBER = N` creates N males and N females (2N initial adults), with
each pair assigned to a randomly selected pond. This convention is documented
but is not treated as a dynamic biological mechanism.

The manuscript is the scientific specification. `supplementary_parameters.csv` is Supplementary Table S1 of the manuscript;
`traceability.csv` maps each
demonstration to the manuscript and C++; `decision_log.md` records the
reconciliation decisions. Fixed examples are stored in `outputs/`.

Version 1.0.1 accompanies the revised manuscript. The pesticide demonstration is
rebuilt around exposure routes: the burden is per pesticide, contact and
overspray both add to it, and one threshold per stage is applied to the total
whatever route delivered it. The terrestrial exposure parameters default to
zero, which switches both routes off, because no amphibian data exist to
parameterise them. Three corrections made to the C++ implementation during
revision are recorded in `traceability.csv`.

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
