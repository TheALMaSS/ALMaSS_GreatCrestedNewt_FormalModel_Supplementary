"""Activity-limited juvenile growth and maturation."""

from dataclasses import dataclass
from collections.abc import Sequence


DEFAULT_START_LENGTH_MM = 42.0
DEFAULT_MATURATION_LENGTH_MM = 63.9
DEFAULT_DAILY_GROWTH_MM = 0.047827
DEFAULT_ACTIVITY_THRESHOLD_DEGREE_DAYS = 22.5


@dataclass(frozen=True)
class JuvenileDevelopmentResult:
    outcome: str
    calendar_day: int
    active_days: int
    length_mm: float


def simulate_juvenile_development(
    five_day_temperature_sums: Sequence[float],
    start_length_mm: float = DEFAULT_START_LENGTH_MM,
    maturation_length_mm: float = DEFAULT_MATURATION_LENGTH_MM,
    daily_growth_mm: float = DEFAULT_DAILY_GROWTH_MM,
    activity_threshold_degree_days: float = DEFAULT_ACTIVITY_THRESHOLD_DEGREE_DAYS,
) -> JuvenileDevelopmentResult:
    """Grow on active days and mature on first reaching the length threshold."""
    if daily_growth_mm <= 0:
        raise ValueError("daily_growth_mm must be positive")
    length = float(start_length_mm)
    active_days = 0
    if length >= maturation_length_mm:
        return JuvenileDevelopmentResult("mature", 0, 0, length)
    for day, temperature_sum in enumerate(five_day_temperature_sums, start=1):
        if temperature_sum >= activity_threshold_degree_days:
            active_days += 1
            length += daily_growth_mm
            if length >= maturation_length_mm:
                return JuvenileDevelopmentResult("mature", day, active_days, length)
    return JuvenileDevelopmentResult("juvenile", len(five_day_temperature_sums), active_days, length)
