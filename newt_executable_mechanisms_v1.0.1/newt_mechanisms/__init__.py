"""Executable demonstrations for selected newt Formal Model mechanisms."""

from .emergence import cumulative_departure_curve, departure_probability
from .egg_development import EggDevelopmentResult, egg_development_increment, simulate_egg_development
from .juvenile_development import JuvenileDevelopmentResult, simulate_juvenile_development
from .larval_food import consume_food, larval_food_demand, renew_pond_food
from .larval_development import LarvalParameters, LarvalResult, simulate_larval_development
from .mortality import (
    WeatherMortality,
    exceeds_free_living_lifespan,
    initial_free_living_mortality,
    stage_survival,
    weather_mortality,
)
from .movement import (
    best_heading,
    inclusive_step_count,
    nearest_pond,
    road_death_probability,
    toroidal_squared_distance,
    wrapped_displacement,
)
from .pesticide import (PesticideUpdate, add_slots, aquatic_update, contact_uptake, decay,
                        effect_occurs, overspray_uptake, terrestrial_update, total_exposure)
from .pond_generation import becomes_pond
from .reproduction import (
    BreedingDayResult,
    ReproductiveState,
    annual_reset,
    breeding_day,
    breeding_entry_allowed,
)
from .seasonal_activity import adult_activity, is_breeding_season
from .temperature import five_day_temperature_sum, is_active

__all__ = [
    "EggDevelopmentResult",
    "BreedingDayResult",
    "JuvenileDevelopmentResult",
    "LarvalParameters",
    "LarvalResult",
    "ReproductiveState",
    "PesticideUpdate",
    "WeatherMortality",
    "adult_activity",
    "annual_reset",
    "breeding_day",
    "breeding_entry_allowed",
    "becomes_pond",
    "best_heading",
    "consume_food",
    "cumulative_departure_curve",
    "departure_probability",
    "egg_development_increment",
    "five_day_temperature_sum",
    "effect_occurs",
    "exceeds_free_living_lifespan",
    "inclusive_step_count",
    "initial_free_living_mortality",
    "is_active",
    "is_breeding_season",
    "terrestrial_update",
    "aquatic_update",
    "larval_food_demand",
    "nearest_pond",
    "renew_pond_food",
    "road_death_probability",
    "simulate_egg_development",
    "simulate_juvenile_development",
    "simulate_larval_development",
    "stage_survival",
    "total_exposure",
    "add_slots",
    "contact_uptake",
    "decay",
    "overspray_uptake",
    "toroidal_squared_distance",
    "weather_mortality",
    "wrapped_displacement",
]
