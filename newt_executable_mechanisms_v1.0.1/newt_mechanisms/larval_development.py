"""Linear larval growth and metamorphosis boundary demonstration."""

from dataclasses import dataclass


@dataclass(frozen=True)
class LarvalParameters:
    start_size_mm: float = 1.0
    upper_size_mm: float = 42.3
    lower_size_mm: float = 42.3
    development_days: int = 84
    daily_growth_mm: float = (42.3 - 1.0) / 84.0


@dataclass(frozen=True)
class LarvalResult:
    outcome: str
    day: int
    size_mm: float


def simulate_larval_development(
    parameters: LarvalParameters = LarvalParameters(),
    max_days: int = 365,
) -> LarvalResult:
    """Run the deterministic growth rule without mortality, food or pesticide effects."""
    size_mm = parameters.start_size_mm
    for day in range(1, max_days + 1):
        size_mm += parameters.daily_growth_mm
        if size_mm >= parameters.upper_size_mm:
            return LarvalResult("metamorphosis", day, size_mm)
        if day >= parameters.development_days:
            outcome = "metamorphosis" if size_mm >= parameters.lower_size_mm else "death"
            return LarvalResult(outcome, day, size_mm)
    return LarvalResult("developing", max_days, size_mm)
