"""Per-pesticide body burden, exposure routes and threshold effect (Section 4.8).

The burden is held per pesticide, mirroring ``TAnimalToxicity::m_pest_amount_vec`` in the
C++ implementation. Exposure routes decide how much pesticide enters the newt; they do not
decide how it responds. One threshold and one survival probability apply to each stage,
whatever route delivered the burden.
"""

from dataclasses import dataclass
from typing import Iterable, Sequence


@dataclass(frozen=True)
class PesticideUpdate:
    burden_slots: tuple[float, ...]
    burden: float
    effect: bool
    routes: tuple[str, ...]


def total_exposure(pesticide_slots: Iterable[float]) -> float:
    """Sum all dynamically loaded eCAG pesticide slots."""
    slots = list(pesticide_slots)
    if any(value < 0 for value in slots):
        raise ValueError("pesticide-slot values cannot be negative")
    return sum(slots)


def decay(burden_slots: Iterable[float], retention: float) -> tuple[float, ...]:
    """Daily elimination: each slot is multiplied by the retention factor.

    Mirrors ``TAnimalToxicity::doDecay``. The factor is the fraction *retained*: 0.0 is
    complete daily elimination, 1.0 is none.
    """
    slots = list(burden_slots)
    if any(value < 0 for value in slots) or not 0.0 <= retention <= 1.0:
        raise ValueError("invalid burden or retention factor")
    return tuple(value * retention for value in slots)


def contact_uptake(
    residue_slots: Iterable[float], body_surface: float, absorption_rate: float
) -> tuple[float, ...]:
    """Uptake by contact with residue on terrestrial surfaces.

    Mirrors ``TAnimalToxicity::doContact``: the per-pesticide residue at the newt's
    location is scaled by the body surface area in contact and the absorbed fraction.
    Both default to zero in the model, which switches the route off.
    """
    slots = list(residue_slots)
    if any(value < 0 for value in slots) or body_surface < 0 or not 0.0 <= absorption_rate <= 1.0:
        raise ValueError("invalid contact-exposure input")
    return tuple(value * body_surface * absorption_rate for value in slots)


def overspray_uptake(
    applied_slots: Iterable[float],
    body_surface: float,
    overspray_chance: float,
    absorption_rate: float,
    draw: float,
) -> tuple[float, ...]:
    """Uptake from direct overspray on a day when a product is applied at this location.

    Mirrors ``TAnimalToxicity::doOverspray``: the dose is what was actually applied to the
    element today, scaled by the body surface presented and the absorbed fraction. The
    individual is hit only if ``draw`` is below ``overspray_chance``; otherwise nothing is
    taken up. Overspray is an exposure route, not a separate effect rule.
    """
    slots = list(applied_slots)
    if (any(value < 0 for value in slots) or body_surface < 0
            or not 0.0 <= overspray_chance <= 1.0
            or not 0.0 <= absorption_rate <= 1.0 or not 0.0 <= draw <= 1.0):
        raise ValueError("invalid overspray-exposure input")
    if draw >= overspray_chance:
        return tuple(0.0 for _ in slots)
    return tuple(value * body_surface * absorption_rate for value in slots)


def add_slots(*slot_sets: Sequence[float]) -> tuple[float, ...]:
    """Add several per-pesticide vectors of the same length."""
    sets = [list(s) for s in slot_sets if s]
    if not sets:
        return ()
    width = len(sets[0])
    if any(len(s) != width for s in sets):
        raise ValueError("pesticide vectors must be the same length")
    return tuple(sum(values) for values in zip(*sets))


def effect_occurs(burden: float, threshold: float, survival_probability: float, draw: float) -> bool:
    """Threshold equality has no effect; an effect occurs when draw exceeds survival."""
    if burden < 0 or threshold < 0 or not 0.0 <= survival_probability <= 1.0 or not 0.0 <= draw <= 1.0:
        raise ValueError("invalid pesticide-effect input")
    return burden > threshold and draw > survival_probability


def terrestrial_update(
    previous_slots: Sequence[float],
    retention: float,
    *,
    in_pond: bool,
    surface_residue_slots: Sequence[float],
    applied_today_slots: Sequence[float],
    contact_body_surface: float,
    contact_absorption_rate: float,
    overspray_body_surface: float,
    overspray_chance: float,
    overspray_absorption_rate: float,
    threshold: float,
    survival_probability: float,
    overspray_draw: float,
    effect_draw: float,
) -> PesticideUpdate:
    """Daily pesticide update for a terrestrial stage (juvenile or adult).

    Yesterday's burden is eliminated first, then the active routes add to it: contact with
    treated surfaces, and direct overspray where a product was applied here today. A newt in
    a pond receives no new terrestrial dose, but its retained burden is still eliminated and
    can still cause an effect. The effect test uses the total burden and the stage's single
    threshold, whatever route delivered it.
    """
    burden_slots = decay(previous_slots, retention)
    routes: list[str] = []
    if not in_pond:
        contact = contact_uptake(surface_residue_slots, contact_body_surface, contact_absorption_rate)
        if any(contact):
            routes.append("contact")
        overspray = overspray_uptake(applied_today_slots, overspray_body_surface,
                                     overspray_chance, overspray_absorption_rate, overspray_draw)
        if any(overspray):
            routes.append("overspray")
        burden_slots = add_slots(burden_slots, contact, overspray)
    burden = sum(burden_slots)
    return PesticideUpdate(burden_slots, burden,
                           effect_occurs(burden, threshold, survival_probability, effect_draw),
                           tuple(routes))


def aquatic_update(
    previous_slots: Sequence[float],
    retention: float,
    pond_exposure: float,
    *,
    threshold: float,
    survival_probability: float,
    effect_draw: float,
) -> PesticideUpdate:
    """Daily pesticide update for an egg or larva.

    Eggs and larvae are in water and cannot be oversprayed, so the pond is their only route.
    A pond element holds a single aggregate residue summed over all pesticide slots, so this
    route is not compound-resolved: the whole amount enters the first slot.
    """
    if pond_exposure < 0:
        raise ValueError("pond exposure cannot be negative")
    burden_slots = list(decay(previous_slots, retention))
    if not burden_slots:
        burden_slots = [0.0]
    burden_slots[0] += pond_exposure
    burden = sum(burden_slots)
    return PesticideUpdate(tuple(burden_slots), burden,
                           effect_occurs(burden, threshold, survival_probability, effect_draw),
                           ("pond",) if pond_exposure > 0 else ())
