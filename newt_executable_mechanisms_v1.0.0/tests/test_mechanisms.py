import unittest

from newt_mechanisms.emergence import cumulative_departure_curve, departure_probability
from newt_mechanisms.egg_development import egg_development_increment, simulate_egg_development
from newt_mechanisms.juvenile_development import simulate_juvenile_development
from newt_mechanisms.larval_food import consume_food, larval_food_demand, renew_pond_food
from newt_mechanisms.larval_development import LarvalParameters, simulate_larval_development
from newt_mechanisms.mortality import exceeds_free_living_lifespan, stage_survival, weather_mortality
from newt_mechanisms.movement import inclusive_step_count, nearest_pond, road_death_probability
from newt_mechanisms.pesticide import (aquatic_update, contact_uptake, decay, effect_occurs,
                                       overspray_uptake, terrestrial_update, total_exposure)
from newt_mechanisms.pond_generation import becomes_pond
from newt_mechanisms.reproduction import ReproductiveState, annual_reset, breeding_day, breeding_entry_allowed
from newt_mechanisms.seasonal_activity import adult_activity, is_breeding_season
from newt_mechanisms.temperature import five_day_temperature_sum, is_active


class TemperatureTests(unittest.TestCase):
    def test_22_5_is_sum_not_mean(self):
        temperatures = [4.5] * 5
        self.assertAlmostEqual(five_day_temperature_sum(temperatures), 22.5)
        self.assertTrue(is_active(temperatures))

    def test_below_threshold_is_inactive(self):
        self.assertFalse(is_active([4.49] * 5))

    def test_requires_five_days(self):
        with self.assertRaises(ValueError):
            five_day_temperature_sum([4.5] * 4)


class EggDevelopmentTests(unittest.TestCase):
    def test_cpp_temperature_transformation(self):
        self.assertAlmostEqual(egg_development_increment(20.0), 20.0 * 20**0.534)

    def test_rounded_temperature_window(self):
        self.assertEqual(egg_development_increment(1.49), 0.0)
        self.assertGreater(egg_development_increment(1.5), 0.0)
        self.assertGreater(egg_development_increment(29.49), 0.0)
        self.assertEqual(egg_development_increment(29.5), 0.0)

    def test_hatches_when_threshold_is_reached(self):
        increment = egg_development_increment(20.0)
        result = simulate_egg_development([20.0] * 20, development_total=increment * 5)
        self.assertEqual(result.outcome, "hatch")
        self.assertEqual(result.day, 5)


class JuvenileDevelopmentTests(unittest.TestCase):
    def test_default_requires_458_active_days(self):
        result = simulate_juvenile_development([22.5] * 458)
        self.assertEqual(result.outcome, "mature")
        self.assertEqual(result.calendar_day, 458)
        self.assertEqual(result.active_days, 458)

    def test_cold_days_pause_growth(self):
        result = simulate_juvenile_development([20.0] * 100 + [22.5] * 458)
        self.assertEqual(result.outcome, "mature")
        self.assertEqual(result.calendar_day, 558)
        self.assertEqual(result.active_days, 458)


class SeasonalActivityTests(unittest.TestCase):
    def test_breeding_window_is_start_inclusive_end_exclusive(self):
        self.assertFalse(is_breeding_season(59, 60, 152))
        self.assertTrue(is_breeding_season(60, 60, 152))
        self.assertTrue(is_breeding_season(151, 60, 152))
        self.assertFalse(is_breeding_season(152, 60, 152))

    def test_temperature_gates_migration_and_breeding(self):
        self.assertEqual(adult_activity(80, 22.49, False, 60, 152), "dormant")
        self.assertEqual(adult_activity(80, 22.5, False, 60, 152), "migrate")
        self.assertEqual(adult_activity(80, 22.5, True, 60, 152), "breed")


class LarvalDevelopmentTests(unittest.TestCase):
    def test_default_metamorphosis_is_day_84(self):
        result = simulate_larval_development()
        self.assertEqual(result.outcome, "metamorphosis")
        self.assertEqual(result.day, 84)
        self.assertAlmostEqual(result.size_mm, 42.3)

    def test_undersized_larva_dies_at_time_threshold(self):
        parameters = LarvalParameters(upper_size_mm=50.0, lower_size_mm=42.3, daily_growth_mm=0.4)
        result = simulate_larval_development(parameters)
        self.assertEqual(result.outcome, "death")
        self.assertEqual(result.day, 84)

    def test_upper_size_can_trigger_early_metamorphosis(self):
        parameters = LarvalParameters(upper_size_mm=40.0)
        result = simulate_larval_development(parameters)
        self.assertEqual(result.outcome, "metamorphosis")
        self.assertLess(result.day, 84)


class EmergenceTests(unittest.TestCase):
    def test_daily_probability_increases(self):
        probabilities = [departure_probability(day) for day in range(1, 31)]
        self.assertEqual(probabilities[0], 1 / 30)
        self.assertEqual(probabilities[-1], 1.0)
        self.assertEqual(probabilities, sorted(probabilities))

    def test_departure_is_cumulative_and_complete(self):
        curve = cumulative_departure_curve()
        cumulative = [row["cumulative_departed"] for row in curve]
        self.assertEqual(cumulative, sorted(cumulative))
        for day, departed in enumerate(cumulative, start=1):
            self.assertAlmostEqual(departed, day / 30)
        self.assertEqual(cumulative[-1], 1.0)
        self.assertEqual(curve[-1]["remaining_in_pond"], 0.0)


class ReproductionTests(unittest.TestCase):
    def test_mate_detection_precedes_egg_laying(self):
        result = breeding_day(ReproductiveState(), male_present=True)
        self.assertTrue(result.state.mated)
        self.assertEqual(result.eggs_laid, 0)
        self.assertEqual(result.action, "mate_detected")

    def test_mated_female_lays_default_daily_batch(self):
        result = breeding_day(ReproductiveState(mated=True), male_present=False)
        self.assertEqual(result.eggs_laid, 5)
        self.assertEqual(result.state.eggs_produced, 5)

    def test_final_batch_is_capped_at_seasonal_quota(self):
        result = breeding_day(
            ReproductiveState(mated=True, eggs_produced=98),
            male_present=False,
            daily_batch=5,
            seasonal_quota=100,
        )
        self.assertEqual(result.eggs_laid, 2)
        self.assertEqual(result.state.eggs_produced, 100)

    def test_quota_prevents_reentry_to_breeding(self):
        self.assertFalse(breeding_entry_allowed(100, 100))
        self.assertTrue(breeding_entry_allowed(99, 100))

    def test_reproductive_inhibition_prevents_egg_laying(self):
        result = breeding_day(
            ReproductiveState(mated=True),
            male_present=False,
            reproductively_inhibited=True,
        )
        self.assertEqual(result.eggs_laid, 0)
        self.assertTrue(result.state.mated)
        self.assertEqual(result.action, "reproductively_inhibited_remain_breeding")

    def test_annual_reset_clears_mating_and_egg_count(self):
        self.assertEqual(annual_reset(ReproductiveState(True, 75)), ReproductiveState())


class LarvalFoodTests(unittest.TestCase):
    def test_demand_scales_with_length(self):
        self.assertAlmostEqual(larval_food_demand(42.3), 0.423)

    def test_exactly_sufficient_food_is_consumed(self):
        survived, remaining = consume_food(0.423, 0.423)
        self.assertTrue(survived)
        self.assertAlmostEqual(remaining, 0.0)

    def test_insufficient_food_is_not_removed(self):
        self.assertEqual(consume_food(0.4, 0.423), (False, 0.4))

    def test_logistic_renewal(self):
        self.assertAlmostEqual(renew_pond_food(50.0, 0.1, 100.0), 52.5)


class MortalityTests(unittest.TestCase):
    def test_stage_survival(self):
        self.assertAlmostEqual(stage_survival(0.048, 28), (1.0 - 0.048) ** 28)

    def test_weather_inputs_are_bounded(self):
        low = weather_mortality(0.0, -20.0)
        high = weather_mortality(1000.0, 20.0)
        self.assertEqual((low.rainfall_mm, low.winter_min_temperature_c), (200.0, -2.0))
        self.assertEqual((high.rainfall_mm, high.winter_min_temperature_c), (650.0, 4.0))
        self.assertGreater(high.adult_daily_mortality, low.adult_daily_mortality)

    def test_juvenile_has_additional_daily_cost(self):
        result = weather_mortality(400.0, 1.0)
        self.assertAlmostEqual(result.juvenile_daily_mortality, result.adult_daily_mortality + 0.001)

    def test_lifespan_boundary_is_strict(self):
        self.assertFalse(exceeds_free_living_lifespan(5210, 100, 5110))
        self.assertTrue(exceeds_free_living_lifespan(5211, 100, 5110))


class PesticideTests(unittest.TestCase):
    TERRESTRIAL = dict(
        surface_residue_slots=[0.0],
        applied_today_slots=[0.0],
        contact_body_surface=0.0,
        contact_absorption_rate=0.0,
        overspray_body_surface=0.0,
        overspray_chance=0.0,
        overspray_absorption_rate=0.0,
        threshold=99.0,
        survival_probability=1.0,
        overspray_draw=0.5,
        effect_draw=0.5,
    )

    def terrestrial(self, previous, retention, **overrides):
        kwargs = dict(self.TERRESTRIAL)
        kwargs.update(overrides)
        return terrestrial_update(previous, retention, **kwargs)

    def test_all_dynamic_slots_are_summed(self):
        self.assertAlmostEqual(total_exposure([0.1, 0.2, 0.3]), 0.6)

    def test_decay_multiplies_every_slot_by_the_retention_factor(self):
        self.assertEqual(decay([2.0, 1.0], 0.25), (0.5, 0.25))
        self.assertEqual(decay([2.0, 1.0], 0.0), (0.0, 0.0))

    def test_threshold_equality_has_no_effect(self):
        self.assertFalse(effect_occurs(1.0, 1.0, 0.5, 0.9))
        self.assertTrue(effect_occurs(1.01, 1.0, 0.5, 0.9))

    def test_contact_uptake_scales_residue_by_surface_and_absorption(self):
        self.assertEqual(contact_uptake([2.0, 4.0], 0.5, 0.5), (0.5, 1.0))

    def test_zero_default_exposure_parameters_disable_the_routes(self):
        """Both terrestrial routes default to zero, so no amphibian-specific values are implied."""
        self.assertEqual(contact_uptake([10.0], 0.0, 0.0), (0.0,))
        self.assertEqual(overspray_uptake([10.0], 0.0, 0.0, 0.0, 0.5), (0.0,))

    def test_overspray_delivers_a_dose_not_a_separate_threshold(self):
        result = self.terrestrial(
            [0.0], 0.0, in_pond=False, applied_today_slots=[10.0],
            overspray_body_surface=0.5, overspray_chance=1.0, overspray_absorption_rate=0.4,
            threshold=1.0, survival_probability=0.0, overspray_draw=0.0,
        )
        self.assertAlmostEqual(result.burden, 2.0)
        self.assertEqual(result.routes, ("overspray",))
        self.assertTrue(result.effect)

    def test_overspray_chance_can_miss_the_individual(self):
        result = self.terrestrial(
            [0.0], 0.0, in_pond=False, applied_today_slots=[10.0],
            overspray_body_surface=1.0, overspray_chance=0.2, overspray_absorption_rate=1.0,
            overspray_draw=0.5,
        )
        self.assertAlmostEqual(result.burden, 0.0)
        self.assertEqual(result.routes, ())

    def test_both_routes_add_to_the_same_burden(self):
        result = self.terrestrial(
            [0.0], 0.0, in_pond=False,
            surface_residue_slots=[1.0], applied_today_slots=[1.0],
            contact_body_surface=1.0, contact_absorption_rate=1.0,
            overspray_body_surface=1.0, overspray_chance=1.0, overspray_absorption_rate=1.0,
            overspray_draw=0.0,
        )
        self.assertAlmostEqual(result.burden, 2.0)
        self.assertEqual(result.routes, ("contact", "overspray"))

    def test_one_threshold_applies_whatever_route_delivered_the_burden(self):
        common = dict(in_pond=False, threshold=1.0, survival_probability=0.0, overspray_draw=0.0)
        by_contact = self.terrestrial(
            [0.0], 0.0, surface_residue_slots=[2.0],
            contact_body_surface=1.0, contact_absorption_rate=1.0, **common)
        by_overspray = self.terrestrial(
            [0.0], 0.0, applied_today_slots=[2.0],
            overspray_body_surface=1.0, overspray_chance=1.0, overspray_absorption_rate=1.0, **common)
        self.assertAlmostEqual(by_contact.burden, by_overspray.burden)
        self.assertEqual(by_contact.effect, by_overspray.effect)

    def test_no_new_terrestrial_dose_in_pond(self):
        result = self.terrestrial(
            [2.0], 0.5, in_pond=True,
            surface_residue_slots=[10.0], applied_today_slots=[10.0],
            contact_body_surface=1.0, contact_absorption_rate=1.0,
            overspray_body_surface=1.0, overspray_chance=1.0, overspray_absorption_rate=1.0,
            overspray_draw=0.0,
        )
        self.assertAlmostEqual(result.burden, 1.0)
        self.assertEqual(result.routes, ())

    def test_retained_burden_can_still_cause_an_effect_in_a_pond(self):
        result = self.terrestrial([4.0], 1.0, in_pond=True, threshold=1.0, survival_probability=0.0)
        self.assertAlmostEqual(result.burden, 4.0)
        self.assertTrue(result.effect)

    def test_aquatic_stages_have_only_the_pond_route(self):
        result = aquatic_update([0.0], 0.0, 2.0, threshold=1.0,
                                survival_probability=0.0, effect_draw=0.5)
        self.assertEqual(result.routes, ("pond",))
        self.assertTrue(result.effect)

    def test_pond_exposure_is_not_compound_resolved(self):
        """A pond holds one aggregate residue, so the whole amount enters the first slot."""
        result = aquatic_update([0.0, 0.0], 0.0, 3.0, threshold=99.0,
                                survival_probability=1.0, effect_draw=0.5)
        self.assertEqual(result.burden_slots, (3.0, 0.0))



class MovementTests(unittest.TestCase):
    def test_step_count_includes_configured_maximum(self):
        self.assertEqual(inclusive_step_count(0.999, 20), 20)

    def test_nearest_pond_uses_toroidal_distance(self):
        self.assertEqual(nearest_pond((0, 0), [(9, 0), (3, 0)], 10, 10), 0)

    def test_road_probability_is_bounded(self):
        self.assertEqual(road_death_probability(0.9, 2), 1.0)


class PondGenerationTests(unittest.TestCase):
    def test_freshwater_boundary_is_inclusive(self):
        self.assertTrue(becomes_pond("freshwater", 4999.0))
        self.assertTrue(becomes_pond("freshwater", 5000.0))
        self.assertFalse(becomes_pond("freshwater", 5001.0))

    def test_zero_disables_conversion_but_retains_existing_ponds(self):
        self.assertFalse(becomes_pond("freshwater", 100.0, 0.0))
        self.assertTrue(becomes_pond("pond", 10000.0, 0.0))


if __name__ == "__main__":
    unittest.main()
