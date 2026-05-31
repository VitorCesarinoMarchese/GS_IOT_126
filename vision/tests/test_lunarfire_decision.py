import unittest

from src.decision import LunarFireDecisionEngine, classify_lunarfire


class LunarFireClassificationTest(unittest.TestCase):
    def test_normal_room_false_positive_prevention(self):
        self.assertEqual(classify_lunarfire(smoke=45, fire=15), ("None", "low"))

    def test_low_confidence_values_are_low_risk(self):
        self.assertEqual(classify_lunarfire(smoke=20, fire=10), ("None", "low"))

    def test_smoke_only_is_medium_risk(self):
        self.assertEqual(classify_lunarfire(smoke=75, fire=20), ("Smoke", "medium"))

    def test_fire_only_is_high_risk(self):
        self.assertEqual(classify_lunarfire(smoke=20, fire=70), ("Fire", "high"))

    def test_smoke_and_fire_high(self):
        self.assertEqual(classify_lunarfire(smoke=75, fire=70), ("Smoke and Fire", "high"))

    def test_critical_fire(self):
        self.assertEqual(classify_lunarfire(smoke=40, fire=85), ("Smoke and Fire", "critical"))

    def test_critical_smoke(self):
        self.assertEqual(classify_lunarfire(smoke=90, fire=20), ("Smoke and Fire", "critical"))


class LunarFireTemporalDecisionTest(unittest.TestCase):
    def test_smoothing_prevents_one_frame_spike(self):
        engine = LunarFireDecisionEngine(smoothing_window=10, alert_window=5, stable_alert_count=3)

        decisions = [
            engine.process(smoke=20, fire=10),
            engine.process(smoke=22, fire=12),
            engine.process(smoke=95, fire=95),
            engine.process(smoke=21, fire=11),
            engine.process(smoke=20, fire=10),
        ]

        self.assertEqual(decisions[-1].final_hazard_status, "None")
        self.assertEqual(decisions[-1].final_risk_level, "low")

    def test_stable_risky_frames_produce_alert(self):
        engine = LunarFireDecisionEngine(smoothing_window=10, alert_window=5, stable_alert_count=3)

        first = engine.process(smoke=75, fire=70)
        second = engine.process(smoke=75, fire=70)
        third = engine.process(smoke=75, fire=70)

        self.assertEqual(first.final_risk_level, "low")
        self.assertEqual(second.final_risk_level, "low")
        self.assertEqual(third.final_hazard_status, "Smoke and Fire")
        self.assertEqual(third.final_risk_level, "high")


if __name__ == "__main__":
    unittest.main()
