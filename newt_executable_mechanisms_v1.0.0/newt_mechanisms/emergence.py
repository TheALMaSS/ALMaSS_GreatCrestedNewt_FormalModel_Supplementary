"""Post-breeding pond-emergence probability demonstration."""


DEFAULT_EMERGENCE_DAYS = 30


def departure_probability(day_since_breeding_end: int, period_days: int = DEFAULT_EMERGENCE_DAYS) -> float:
    """Conditional daily departure probability for an individual still present."""
    if period_days <= 0:
        raise ValueError("period_days must be positive")
    if day_since_breeding_end <= 0:
        return 0.0
    if day_since_breeding_end >= period_days:
        return 1.0
    return 1.0 / (period_days - day_since_breeding_end + 1)


def cumulative_departure_curve(period_days: int = DEFAULT_EMERGENCE_DAYS) -> list[dict[str, float | int]]:
    """Return expected remaining and departed proportions through the period."""
    remaining = 1.0
    rows: list[dict[str, float | int]] = []
    for day in range(1, period_days + 1):
        daily_probability = departure_probability(day, period_days)
        remaining *= 1.0 - daily_probability
        rows.append(
            {
                "day": day,
                "daily_departure_probability": daily_probability,
                "cumulative_departed": 1.0 - remaining,
                "remaining_in_pond": remaining,
            }
        )
    return rows
