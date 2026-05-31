import unittest

from src.roboflow_client import parse_prediction


class RoboflowClientParseTest(unittest.TestCase):
    def test_parse_prediction_extracts_smoke_and_fire_confidence_scores(self):
        prediction = parse_prediction(
            {
                "top": "Smoke and Fire",
                "confidence": 0.44,
                "predictions": {
                    "None": {"confidence": 0.10},
                    "Smoke": {"confidence": 0.45},
                    "Fire": {"confidence": 0.15},
                    "Smoke and Fire": {"confidence": 0.44},
                },
            }
        )

        self.assertEqual(prediction.hazard_status, "Smoke and Fire")
        self.assertEqual(prediction.confidence, 0.44)
        self.assertEqual(prediction.smoke_confidence, 45.0)
        self.assertEqual(prediction.fire_confidence, 44.0)

    def test_parse_top_only_smoke_and_fire_uses_top_confidence_for_both_signals(self):
        prediction = parse_prediction({"top": "Smoke and Fire", "confidence": 0.44})

        self.assertEqual(prediction.smoke_confidence, 44.0)
        self.assertEqual(prediction.fire_confidence, 44.0)


if __name__ == "__main__":
    unittest.main()
