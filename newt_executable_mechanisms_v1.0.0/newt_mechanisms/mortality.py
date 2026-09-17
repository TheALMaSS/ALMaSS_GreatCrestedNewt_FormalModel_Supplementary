"""Stage-background, weather-driven and lifespan mortality rules (Section 4.7)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class WeatherMortality:
    rainfall_mm: float
    winter_min_temperature_c: float
    adult_daily_mortality: float
    juvenile_daily_mortality: float


def stage_survival(daily_mortality: float, days: int) -> float:
    if not 0.0 <= daily_mortality <= 1.0 or days < 0:
        raise ValueError("invalid mortality probability or duration")
    return (1.0 - daily_mortality) ** days


def initial_free_living_mortality(stochastic_draw: float = 0.5) -> tuple[float, float]:
    """Initial adult and juvenile rates before a complete winter is available."""
    if not 0.0 <= stochastic_draw <= 1.0:
        raise ValueError("stochastic_draw must lie in [0,1]")
    adult = (1.0 - 0.5 ** (1.0 / 365.0)) * (0.9 + 0.2 * stochastic_draw)
    return adult, adult + 0.001


def weather_mortality(
    rainfall_mm: float,
    winter_min_temperature_c: float,
    stochastic_draw: float = 0.5,
    rainfall_slope: float = 0.0016,
    temperature_slope: float = 0.10,
) -> WeatherMortality:
    """Reproduce the 1 March Griffiths weather-survival update."""
    if not 0.0 <= stochastic_draw <= 1.0:
        raise ValueError("stochastic_draw must lie in [0,1]")
    rain = min(650.0, max(200.0, rainfall_mm))
    temp = min(4.0, max(-2.0, winter_min_temperature_c))
    annual_rain_survival = 1.0 - (rain - 200.0) * rainfall_slope
    annual_temp_survival = 1.0 - (temp + 2.0) * temperature_slope
    daily_rain_survival = annual_rain_survival ** (1.0 / 365.0)
    daily_temp_survival = annual_temp_survival ** (1.0 / 365.0)
    adult = (1.0 - (daily_rain_survival + daily_temp_survival) / 2.0) * (
        0.9 + 0.2 * stochastic_draw
    )
    return WeatherMortality(rain, temp, adult, adult + 0.001)


def exceeds_free_living_lifespan(
    total_age_days: int, age_at_juvenile_start: int, lifespan_days: int = 14 * 365
) -> bool:
    """The boundary is strict: death occurs only after the limit is exceeded."""
    if min(total_age_days, age_at_juvenile_start, lifespan_days) < 0:
        raise ValueError("ages cannot be negative")
    return total_age_days - age_at_juvenile_start > lifespan_days
