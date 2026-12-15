"""Single-pool pesticide burden and threshold-effect demonstration (Section 4.8)."""

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class PesticideUpdate:
    burden: float
    effect: bool
    pathway: str


def total_exposure(pesticide_slots: Iterable[float]) -> float:
    """Sum all dynamically loaded eCAG pesticide slots at a location."""
    slots = list(pesticide_slots)
    if any(value < 0 for value in slots):
        raise ValueError("pesticide-slot values cannot be negative")
    return sum(slots)


def update_burden(previous: float, retention: float, exposure_slots: Iterable[float]) -> float:
    if previous < 0 or not 0.0 <= retention <= 1.0:
        raise ValueError("invalid burden or retention factor")
    return previous * retention + total_exposure(exposure_slots)


def effect_occurs(burden: float, threshold: float, survival_probability: float, draw: float) -> bool:
    """Threshold equality has no effect; an effect occurs when draw exceeds survival."""
    if burden < 0 or threshold < 0 or not 0.0 <= survival_probability <= 1.0 or not 0.0 <= draw <= 1.0:
        raise ValueError("invalid pesticide-effect input")
    return burden > threshold and draw > survival_probability


def terrestrial_update(
    previous: float,
    retention: float,
    exposure_slots: Iterable[float],
    *,
    in_pond: bool,
    oversprayed: bool,
    environmental_threshold: float,
    overspray_threshold: float,
    environmental_survival: float,
    overspray_survival: float,
    draw: float,
) -> PesticideUpdate:
    """Daily pesticide update for a terrestrial stage (juvenile or adult).

    The two effect pathways are mutually exclusive. Overspray is tested only when the
    landscape reports overspray at the individual's location and the individual is on
    land; on every other day the environmental-concentration pathway is tested. A newt
    in a pond receives no new terrestrial dose, so it cannot be oversprayed, but its
    retained burden is still eliminated and can still cause an effect.
    """
    exposure = [] if in_pond else exposure_slots
    burden = update_burden(previous, retention, exposure)
    overspray_pathway = oversprayed and not in_pond
    pathway = "overspray" if overspray_pathway else "environmental"
    threshold = overspray_threshold if overspray_pathway else environmental_threshold
    survival = overspray_survival if overspray_pathway else environmental_survival
    return PesticideUpdate(burden, effect_occurs(burden, threshold, survival, draw), pathway)


def aquatic_update(
    previous: float,
    retention: float,
    pond_exposure: float,
    *,
    threshold: float,
    survival_probability: float,
    draw: float,
) -> PesticideUpdate:
    """Daily pesticide update for an egg or larva.

    Eggs and larvae are in water and cannot be oversprayed, so only the pond pathway
    exists for them.
    """
    burden = update_burden(previous, retention, [pond_exposure])
    return PesticideUpdate(burden, effect_occurs(burden, threshold, survival_probability, draw), "pond")
