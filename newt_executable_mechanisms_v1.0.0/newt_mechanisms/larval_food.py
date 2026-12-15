"""Larval food demand and shared pond-resource demonstration (Section 4.2)."""


def larval_food_demand(length_mm: float, coefficient: float = 0.01) -> float:
    """Return daily demand; demand scales with larval length, not total age."""
    if length_mm < 0 or coefficient < 0:
        raise ValueError("length and coefficient cannot be negative")
    return length_mm * coefficient


def consume_food(available: float, demand: float) -> tuple[bool, float]:
    """Apply the inclusive food boundary used by Pond::SubtractLarvalFood.

    Food is removed only when the pool covers the demand, so a larva that fails to feed
    does not deplete food for larvae processed after it on the same day.
    """
    if available < 0 or demand < 0:
        raise ValueError("available food and demand cannot be negative")
    if available >= demand:
        return True, available - demand
    return False, available


def renew_pond_food(food: float, growth_rate: float, carrying_capacity: float) -> float:
    """Apply one logistic renewal step: N(t+1)=N+Nr(1-N/K)."""
    if food < 0 or growth_rate < 0 or carrying_capacity <= 0:
        raise ValueError("invalid pond-resource parameter")
    return food + food * growth_rate * (1.0 - food / carrying_capacity)
