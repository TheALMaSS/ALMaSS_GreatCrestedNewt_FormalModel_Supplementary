"""Temperature-dependent egg development and hatching."""

from dataclasses import dataclass
from math import floor
from collections.abc import Sequence


DEFAULT_DEVELOPMENT_TOTAL = 900.0
DEFAULT_EXPONENT = 0.534
MIN_ROUNDED_TEMPERATURE_C = 2
MAX_ROUNDED_TEMPERATURE_C = 29


def cpp_round_positive(value: float) -> int:
    """Reproduce C++ ``round`` for the non-negative temperatures used here."""
    return int(floor(value + 0.5))


def egg_development_increment(
    daily_mean_temperature_c: float,
    exponent: float = DEFAULT_EXPONENT,
) -> float:
    """Return one day's effective degree-day increment.

    The C++ uses the rounded temperature to select a precomputed multiplier,
    but multiplies that value by the unrounded temperature. Thus, for daily
    mean temperature ``T`` and ``r = round(T)``, the increment is
    ``T * r**exponent`` when ``2 <= r <= 29`` and zero otherwise.
    """
    rounded = cpp_round_positive(daily_mean_temperature_c)
    if rounded < MIN_ROUNDED_TEMPERATURE_C or rounded > MAX_ROUNDED_TEMPERATURE_C:
        return 0.0
    return daily_mean_temperature_c * rounded**exponent


@dataclass(frozen=True)
class EggDevelopmentResult:
    outcome: str
    day: int
    cumulative_development: float


def simulate_egg_development(
    daily_mean_temperatures_c: Sequence[float],
    development_total: float = DEFAULT_DEVELOPMENT_TOTAL,
) -> EggDevelopmentResult:
    """Accumulate development and hatch on the first day reaching the threshold."""
    if development_total <= 0:
        raise ValueError("development_total must be positive")
    cumulative = 0.0
    for day, temperature in enumerate(daily_mean_temperatures_c, start=1):
        cumulative += egg_development_increment(temperature)
        if cumulative >= development_total:
            return EggDevelopmentResult("hatch", day, cumulative)
    return EggDevelopmentResult("unhatched", len(daily_mean_temperatures_c), cumulative)
