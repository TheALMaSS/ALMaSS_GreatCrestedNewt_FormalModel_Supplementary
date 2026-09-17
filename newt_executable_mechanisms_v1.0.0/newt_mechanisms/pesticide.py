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


def juvenile_update(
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
    exposure = [] if in_pond else exposure_slots
    burden = update_burden(previous, retention, exposure)
    pathway = "overspray" if oversprayed else "environmental"
    threshold = overspray_threshold if oversprayed else environmental_threshold
    survival = overspray_survival if oversprayed else environmental_survival
    return PesticideUpdate(burden, effect_occurs(burden, threshold, survival, draw), pathway)
