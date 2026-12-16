"""Generate fixed example outputs for the reconciled mechanism blocks."""

import csv
import sys
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE_ROOT))

from newt_mechanisms.emergence import cumulative_departure_curve
from newt_mechanisms.egg_development import egg_development_increment, simulate_egg_development
from newt_mechanisms.juvenile_development import simulate_juvenile_development
from newt_mechanisms.larval_food import consume_food, larval_food_demand, renew_pond_food
from newt_mechanisms.larval_development import LarvalParameters, simulate_larval_development
from newt_mechanisms.mortality import stage_survival, weather_mortality
from newt_mechanisms.movement import inclusive_step_count, nearest_pond, road_death_probability, toroidal_squared_distance
from newt_mechanisms.pesticide import (aquatic_update, contact_uptake, decay, effect_occurs,
                                       overspray_uptake, terrestrial_update, total_exposure)
from newt_mechanisms.pond_generation import becomes_pond
from newt_mechanisms.reproduction import ReproductiveState, annual_reset, breeding_day
from newt_mechanisms.seasonal_activity import adult_activity, is_breeding_season
from newt_mechanisms.temperature import five_day_temperature_sum, is_active


OUTPUT_DIR = PACKAGE_ROOT / "outputs"


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)

    temperature_rows = []
    for daily_mean in (4.0, 4.49, 4.5, 5.0):
        series = [daily_mean] * 5
        temperature_rows.append(
            {
                "daily_mean_c": daily_mean,
                "five_day_sum_degree_days": five_day_temperature_sum(series),
                "active": is_active(series),
            }
        )
    write_csv(
        OUTPUT_DIR / "temperature_activity.csv",
        ["daily_mean_c", "five_day_sum_degree_days", "active"],
        temperature_rows,
    )

    egg_rows = []
    for temperature in (1.49, 1.5, 5.0, 10.0, 15.0, 20.0, 25.0, 29.49, 29.5):
        result = simulate_egg_development([temperature] * 400)
        egg_rows.append(
            {
                "daily_mean_temperature_c": temperature,
                "daily_development_increment": egg_development_increment(temperature),
                "outcome": result.outcome,
                "hatch_day": result.day if result.outcome == "hatch" else "",
                "cumulative_development": result.cumulative_development,
            }
        )
    write_csv(
        OUTPUT_DIR / "egg_development.csv",
        ["daily_mean_temperature_c", "daily_development_increment", "outcome", "hatch_day", "cumulative_development"],
        egg_rows,
    )

    juvenile_rows = []
    for label, series in (
        ("all_active", [22.5] * 600),
        ("100_cold_then_active", [20.0] * 100 + [22.5] * 600),
        ("alternating", [22.5 if day % 2 else 20.0 for day in range(1, 1001)]),
    ):
        result = simulate_juvenile_development(series)
        juvenile_rows.append(
            {
                "scenario": label,
                "outcome": result.outcome,
                "calendar_day": result.calendar_day,
                "active_days": result.active_days,
                "length_mm": result.length_mm,
            }
        )
    write_csv(
        OUTPUT_DIR / "juvenile_maturation.csv",
        ["scenario", "outcome", "calendar_day", "active_days", "length_mm"],
        juvenile_rows,
    )

    seasonal_rows = []
    for day in (59, 60, 80, 151, 152):
        for temperature_sum in (22.49, 22.5):
            for in_pond in (False, True):
                seasonal_rows.append(
                    {
                        "day_of_year": day,
                        "five_day_temperature_sum": temperature_sum,
                        "in_pond": in_pond,
                        "breeding_season": is_breeding_season(day, 60, 152),
                        "adult_activity": adult_activity(day, temperature_sum, in_pond, 60, 152),
                    }
                )
    write_csv(
        OUTPUT_DIR / "seasonal_activity.csv",
        ["day_of_year", "five_day_temperature_sum", "in_pond", "breeding_season", "adult_activity"],
        seasonal_rows,
    )

    larval_rows = []
    for label, parameters in (
        ("default", LarvalParameters()),
        ("slow_growth", LarvalParameters(upper_size_mm=50.0, lower_size_mm=42.3, daily_growth_mm=0.4)),
        ("lower_upper_threshold", LarvalParameters(upper_size_mm=40.0)),
    ):
        result = simulate_larval_development(parameters)
        larval_rows.append(
            {"scenario": label, "outcome": result.outcome, "day": result.day, "size_mm": result.size_mm}
        )
    write_csv(OUTPUT_DIR / "larval_outcomes.csv", ["scenario", "outcome", "day", "size_mm"], larval_rows)

    emergence_rows = cumulative_departure_curve()
    write_csv(
        OUTPUT_DIR / "post_breeding_emergence.csv",
        ["day", "daily_departure_probability", "cumulative_departed", "remaining_in_pond"],
        emergence_rows,
    )

    state = ReproductiveState()
    reproduction_rows = []
    for day in range(1, 24):
        result = breeding_day(state, male_present=True)
        state = result.state
        reproduction_rows.append(
            {
                "breeding_day": day,
                "action": result.action,
                "eggs_laid": result.eggs_laid,
                "cumulative_eggs": state.eggs_produced,
                "mated": state.mated,
            }
        )
        if state.eggs_produced >= 100:
            break
    reset_state = annual_reset(state)
    reproduction_rows.append(
        {
            "breeding_day": "1_January_reset",
            "action": "annual_reset",
            "eggs_laid": 0,
            "cumulative_eggs": reset_state.eggs_produced,
            "mated": reset_state.mated,
        }
    )
    write_csv(
        OUTPUT_DIR / "female_reproduction.csv",
        ["breeding_day", "action", "eggs_laid", "cumulative_eggs", "mated"],
        reproduction_rows,
    )

    food_rows = []
    for length, available in ((1.0, 0.01), (42.3, 0.423), (42.3, 0.4)):
        demand = larval_food_demand(length)
        survived, remaining = consume_food(available, demand)
        food_rows.append({"length_mm": length, "available_before": available, "demand": demand,
                          "survived": survived, "available_after": remaining})
    food_rows.append({"length_mm": "renewal", "available_before": 50.0, "demand": "",
                      "survived": "", "available_after": renew_pond_food(50.0, 0.1, 100.0)})
    write_csv(OUTPUT_DIR / "larval_food.csv",
              ["length_mm", "available_before", "demand", "survived", "available_after"], food_rows)

    survival_rows = [
        {"stage": "egg", "daily_mortality": 0.048, "days": 28, "survival": stage_survival(0.048, 28)},
        {"stage": "larva", "daily_mortality": 0.015, "days": 84, "survival": stage_survival(0.015, 84)},
    ]
    write_csv(OUTPUT_DIR / "stage_background_survival.csv",
              ["stage", "daily_mortality", "days", "survival"], survival_rows)

    weather_rows = []
    for rain, temp, draw in ((100, -10, 0.5), (400, 1, 0.5), (800, 10, 0.5), (400, 1, 0.0), (400, 1, 1.0)):
        result = weather_mortality(rain, temp, draw)
        weather_rows.append({"rainfall_input_mm": rain, "winter_temperature_input_c": temp,
                             "stochastic_draw": draw, "bounded_rainfall_mm": result.rainfall_mm,
                             "bounded_temperature_c": result.winter_min_temperature_c,
                             "adult_daily_mortality": result.adult_daily_mortality,
                             "juvenile_daily_mortality": result.juvenile_daily_mortality})
    write_csv(OUTPUT_DIR / "weather_mortality.csv",
              ["rainfall_input_mm", "winter_temperature_input_c", "stochastic_draw",
               "bounded_rainfall_mm", "bounded_temperature_c", "adult_daily_mortality",
               "juvenile_daily_mortality"], weather_rows)

    pesticide_rows = []
    for label, previous, retention, surface, applied, draw in (
        ("zero_defaults_no_uptake", [1.0], 0.5, [5.0], [5.0], 0.5),
        ("contact_only", [1.0], 0.5, [5.0], [0.0], 0.5),
        ("overspray_only", [1.0], 0.5, [0.0], [5.0], 0.0),
        ("both_routes", [1.0], 0.5, [5.0], [5.0], 0.0),
    ):
        zero = label == "zero_defaults_no_uptake"
        surface_area = 0.0 if zero else 0.1
        absorption = 0.0 if zero else 0.5
        chance = 0.0 if zero else 1.0
        result = terrestrial_update(
            previous, retention, in_pond=False,
            surface_residue_slots=surface, applied_today_slots=applied,
            contact_body_surface=surface_area, contact_absorption_rate=absorption,
            overspray_body_surface=surface_area, overspray_chance=chance,
            overspray_absorption_rate=absorption,
            threshold=0.6, survival_probability=0.0,
            overspray_draw=draw, effect_draw=0.9,
        )
        pesticide_rows.append({"scenario": label, "previous_burden": sum(previous),
                               "retention": retention,
                               "surface_residue_total": total_exposure(surface),
                               "applied_today_total": total_exposure(applied),
                               "body_surface": surface_area, "absorption_rate": absorption,
                               "overspray_chance": chance,
                               "routes": "|".join(result.routes) or "none",
                               "updated_burden": round(result.burden, 6),
                               "threshold": 0.6, "effect": result.effect})
    write_csv(OUTPUT_DIR / "pesticide_body_burden.csv",
              ["scenario", "previous_burden", "retention", "surface_residue_total",
               "applied_today_total", "body_surface", "absorption_rate", "overspray_chance",
               "routes", "updated_burden", "threshold", "effect"], pesticide_rows)

    pathway_rows = []
    for label, stage, in_pond, applied in (
        ("juvenile_oversprayed_on_land", "juvenile", False, [2.0]),
        ("juvenile_no_application", "juvenile", False, [0.0]),
        ("adult_oversprayed_on_land", "adult", False, [2.0]),
        ("adult_no_application", "adult", False, [0.0]),
        ("adult_in_pond_application_reported", "adult", True, [2.0]),
    ):
        result = terrestrial_update(
            [1.0], 0.5, in_pond=in_pond,
            surface_residue_slots=[1.0], applied_today_slots=applied,
            contact_body_surface=0.1, contact_absorption_rate=0.5,
            overspray_body_surface=0.1, overspray_chance=1.0, overspray_absorption_rate=0.5,
            threshold=0.5, survival_probability=0.0,
            overspray_draw=0.0, effect_draw=0.9,
        )
        pathway_rows.append({"scenario": label, "stage": stage, "in_pond": in_pond,
                             "application_reported": any(applied),
                             "routes": "|".join(result.routes) or "none",
                             "updated_burden": round(result.burden, 6), "effect": result.effect})
    for label, pond_exposure in (("egg_or_larva_below_threshold", 0.2),
                                 ("egg_or_larva_above_threshold", 2.0)):
        result = aquatic_update([0.0], 0.0, pond_exposure, threshold=0.5,
                                survival_probability=0.0, effect_draw=0.9)
        pathway_rows.append({"scenario": label, "stage": "egg_or_larva", "in_pond": True,
                             "application_reported": False,
                             "routes": "|".join(result.routes) or "none",
                             "updated_burden": round(result.burden, 6), "effect": result.effect})
    write_csv(OUTPUT_DIR / "pesticide_pathways.csv",
              ["scenario", "stage", "in_pond", "application_reported", "routes",
               "updated_burden", "effect"], pathway_rows)

    movement_rows = []
    for draw in (0.0, 0.5, 0.999):
        movement_rows.append({"random_draw": draw, "maximum_steps": 20,
                              "sampled_steps": inclusive_step_count(draw, 20),
                              "small_road_death_probability": road_death_probability(0.05, 1),
                              "large_road_death_probability": road_death_probability(0.05, 2)})
    write_csv(OUTPUT_DIR / "movement_rules.csv",
              ["random_draw", "maximum_steps", "sampled_steps", "small_road_death_probability",
               "large_road_death_probability"], movement_rows)

    position, ponds, width, height = (0, 0), [(9, 0), (3, 0)], 10, 10
    target = nearest_pond(position, ponds, width, height)
    migration_rows = [{"pond_index": i, "pond_x": pond[0], "pond_y": pond[1],
                       "toroidal_squared_distance": toroidal_squared_distance(position, pond, width, height),
                       "selected": i == target} for i, pond in enumerate(ponds)]
    write_csv(OUTPUT_DIR / "migration_targets.csv",
              ["pond_index", "pond_x", "pond_y", "toroidal_squared_distance", "selected"], migration_rows)

    pond_rows = [{"element_type": kind, "area_m2": area, "maximum_pond_size_m2": limit,
                  "pond_after_preprocessing": becomes_pond(kind, area, limit)}
                 for kind, area, limit in (("freshwater", 4999, 5000), ("freshwater", 5000, 5000),
                                           ("freshwater", 5001, 5000), ("freshwater", 100, 0),
                                           ("pond", 10000, 0))]
    write_csv(OUTPUT_DIR / "pond_generation.csv",
              ["element_type", "area_m2", "maximum_pond_size_m2", "pond_after_preprocessing"], pond_rows)


if __name__ == "__main__":
    main()
