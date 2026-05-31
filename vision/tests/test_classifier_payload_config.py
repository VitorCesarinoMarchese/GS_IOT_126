import os
import unittest
from datetime import datetime, timezone
from unittest.mock import patch

from src.classifier import RoboflowPrediction, classify_detection, classify_with_heuristics
from src.config import RoboflowConfig
from src.opencv_metrics import VisionMetrics
from src.payload import build_detection_payload


class ClassifierTest(unittest.TestCase):
    def test_high_confidence_fire_signal_maps_to_backend_high(self):
        metrics = VisionMetrics(
            brightness=100.0,
            contrast=35.0,
            blur_score=80.0,
            smoke_score=20.0,
            fire_score=30.0,
            red_orange_ratio=0.08,
            edge_density=0.04,
        )

        result = classify_detection(
            RoboflowPrediction(hazard_status="Fire", confidence=0.92),
            metrics,
        )

        self.assertEqual(result.hazard_status, "Smoke and Fire")
        self.assertEqual(result.risk_level, "high")
        self.assertEqual(result.model_provider, "roboflow")
        self.assertEqual(result.confidence, 0.92)
        self.assertEqual(result.classified_risk_level, "critical")

    def test_smoke_and_fire_takes_high_risk_priority(self):
        metrics = VisionMetrics(
            brightness=90.0,
            contrast=12.0,
            blur_score=10.0,
            smoke_score=88.0,
            fire_score=82.0,
            red_orange_ratio=0.30,
            edge_density=0.01,
        )

        result = classify_detection(
            RoboflowPrediction(hazard_status="Smoke and Fire", confidence=0.80),
            metrics,
        )

        self.assertEqual(result.hazard_status, "Smoke and Fire")
        self.assertEqual(result.risk_level, "high")

    def test_low_confidence_fire_prediction_is_downgraded(self):
        metrics = VisionMetrics(
            brightness=110.0,
            contrast=42.0,
            blur_score=90.0,
            smoke_score=20.0,
            fire_score=0.0,
            red_orange_ratio=0.0,
            edge_density=0.05,
        )

        result = classify_detection(
            RoboflowPrediction(hazard_status="Fire", confidence=0.15),
            metrics,
        )

        self.assertEqual(result.hazard_status, "None")
        self.assertEqual(result.risk_level, "low")
        self.assertEqual(result.model_provider, "roboflow")

    def test_separate_roboflow_scores_keep_only_smoke_when_fire_is_low(self):
        metrics = VisionMetrics(
            brightness=120.0,
            contrast=22.0,
            blur_score=35.0,
            smoke_score=66.0,
            fire_score=0.0,
            red_orange_ratio=0.0,
            edge_density=0.03,
        )

        result = classify_detection(
            RoboflowPrediction(hazard_status="Smoke and Fire", confidence=0.88, smoke_confidence=75.0, fire_confidence=0.0),
            metrics,
        )

        self.assertEqual(result.hazard_status, "Smoke")
        self.assertEqual(result.risk_level, "medium")

    def test_roboflow_scores_prevent_low_confidence_smoke_and_fire_alert(self):
        metrics = VisionMetrics(
            brightness=110.0,
            contrast=42.0,
            blur_score=90.0,
            smoke_score=45.0,
            fire_score=15.0,
            red_orange_ratio=0.02,
            edge_density=0.05,
        )

        result = classify_detection(
            RoboflowPrediction(hazard_status="Smoke and Fire", confidence=0.90, smoke_confidence=45.0, fire_confidence=15.0),
            metrics,
        )

        self.assertEqual(result.hazard_status, "None")
        self.assertEqual(result.risk_level, "low")
        self.assertEqual(result.raw_smoke_score, 45.0)
        self.assertEqual(result.raw_fire_score, 15.0)
        self.assertEqual(result.classified_hazard_status, "None")
        self.assertEqual(result.classified_risk_level, "low")

    def test_critical_internal_risk_maps_to_backend_high(self):
        metrics = VisionMetrics(
            brightness=140.0,
            contrast=55.0,
            blur_score=130.0,
            smoke_score=40.0,
            fire_score=85.0,
            red_orange_ratio=0.18,
            edge_density=0.09,
        )

        result = classify_detection(
            RoboflowPrediction(hazard_status="Fire", confidence=0.92, smoke_confidence=40.0, fire_confidence=85.0),
            metrics,
        )

        self.assertEqual(result.hazard_status, "Smoke and Fire")
        self.assertEqual(result.risk_level, "high")
        self.assertEqual(result.classified_risk_level, "critical")

    def test_fallback_heuristics_classify_smoke_when_roboflow_missing(self):
        metrics = VisionMetrics(
            brightness=120.0,
            contrast=10.0,
            blur_score=30.0,
            smoke_score=72.0,
            fire_score=5.0,
            red_orange_ratio=0.01,
            edge_density=0.02,
        )

        result = classify_with_heuristics(metrics)

        self.assertEqual(result.hazard_status, "Smoke")
        self.assertEqual(result.risk_level, "medium")
        self.assertEqual(result.model_provider, "opencv-fallback")

    def test_prediction_class_names_are_normalized(self):
        metrics = VisionMetrics(
            brightness=100.0,
            contrast=35.0,
            blur_score=80.0,
            smoke_score=20.0,
            fire_score=30.0,
            red_orange_ratio=0.08,
            edge_density=0.04,
        )

        result = classify_detection(RoboflowPrediction(hazard_status="smoke_and_fire", confidence=88), metrics)

        self.assertEqual(result.hazard_status, "Smoke and Fire")
        self.assertEqual(result.confidence, 0.88)


class PayloadTest(unittest.TestCase):
    def test_build_detection_payload_uses_backend_json_contract(self):
        metrics = VisionMetrics(
            brightness=82.5,
            contrast=33.2,
            blur_score=150.4,
            smoke_score=68.5,
            fire_score=91.2,
            red_orange_ratio=0.28,
            edge_density=0.11,
        )
        result = classify_detection(
            RoboflowPrediction(hazard_status="Smoke and Fire", confidence=0.94),
            metrics,
        )
        captured_at = datetime(2026, 5, 30, 15, 30, tzinfo=timezone.utc)

        payload = build_detection_payload(
            device_id="lunar-fire-camera-01",
            result=result,
            frame_source="webcam",
            captured_at=captured_at,
            image_path="snapshots/high-risk.jpg",
        )

        self.assertEqual(payload["deviceId"], "lunar-fire-camera-01")
        self.assertEqual(payload["hazardStatus"], "Smoke and Fire")
        self.assertEqual(payload["riskLevel"], "high")
        self.assertEqual(payload["confidence"], 0.94)
        self.assertEqual(payload["brightness"], 82.5)
        self.assertEqual(payload["contrast"], 33.2)
        self.assertEqual(payload["blurScore"], 150.4)
        self.assertEqual(payload["smokeScore"], 68.5)
        self.assertEqual(payload["fireScore"], 91.2)
        self.assertEqual(payload["redOrangeRatio"], 0.28)
        self.assertEqual(payload["edgeDensity"], 0.11)
        self.assertEqual(payload["frameSource"], "webcam")
        self.assertEqual(payload["modelProvider"], "roboflow")
        self.assertEqual(payload["capturedAt"], "2026-05-30T15:30:00Z")
        self.assertEqual(payload["imagePath"], "snapshots/high-risk.jpg")


class ConfigTest(unittest.TestCase):
    def test_missing_roboflow_environment_variables_are_reported(self):
        clean_env = {key: value for key, value in os.environ.items() if not key.startswith("ROBOFLOW_")}
        with patch.dict(os.environ, clean_env, clear=True):
            config = RoboflowConfig.from_env()

        self.assertEqual(
            config.missing_fields(),
            [
                "ROBOFLOW_API_KEY",
                "ROBOFLOW_MODEL_ID",
                "ROBOFLOW_MODEL_VERSION",
                "ROBOFLOW_INFERENCE_URL",
            ],
        )
        self.assertIn("ROBOFLOW_API_KEY", config.missing_message())


if __name__ == "__main__":
    unittest.main()
