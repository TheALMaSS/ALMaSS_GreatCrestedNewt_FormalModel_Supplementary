"""Calendar and temperature gates for adult seasonal activity."""


def is_breeding_season(day_of_year: int, start_day: int, end_day: int) -> bool:
    """Return True in the half-open breeding interval [start_day, end_day)."""
    if not 1 <= day_of_year <= 365:
        raise ValueError("day_of_year must be between 1 and 365")
    if not 1 <= start_day < end_day <= 365:
        raise ValueError("breeding-season bounds must satisfy 1 <= start < end <= 365")
    return start_day <= day_of_year < end_day


def adult_activity(
    day_of_year: int,
    five_day_temperature_sum: float,
    in_pond: bool,
    start_day: int,
    end_day: int,
    activity_threshold_degree_days: float = 22.5,
) -> str:
    """Return the high-level adult activity implied by calendar, temperature and location."""
    if five_day_temperature_sum < activity_threshold_degree_days:
        return "dormant"
    if is_breeding_season(day_of_year, start_day, end_day):
        return "breed" if in_pond else "migrate"
    return "terrestrial_activity"
