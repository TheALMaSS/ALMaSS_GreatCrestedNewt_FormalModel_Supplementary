"""Five-day cumulative-temperature activity rule."""

from collections.abc import Sequence


DEFAULT_WINDOW_DAYS = 5
DEFAULT_THRESHOLD_DEGREE_DAYS = 22.5


def five_day_temperature_sum(daily_mean_temperatures_c: Sequence[float]) -> float:
    """Return the sum of exactly five daily mean temperatures in degree-days."""
    if len(daily_mean_temperatures_c) != DEFAULT_WINDOW_DAYS:
        raise ValueError("Exactly five daily mean temperatures are required")
    return float(sum(daily_mean_temperatures_c))


def is_active(
    daily_mean_temperatures_c: Sequence[float],
    threshold_degree_days: float = DEFAULT_THRESHOLD_DEGREE_DAYS,
) -> bool:
    """Return True when the five-day sum reaches or exceeds the threshold."""
    return five_day_temperature_sum(daily_mean_temperatures_c) >= threshold_degree_days
