import os
import unittest
from datetime import datetime, timezone
from unittest.mock import patch

from src.classifier import RoboflowPrediction, classify_detection, classify_with_heuristics
from src.config import RoboflowConfig
from src.opencv_metrics import VisionMetrics
from src.payload import build_detection_payload


class ClassifierTest(unittest.TestCase):
    def test_roboflow_prediction_is_primary_and_critical_status_is_high_risk(self):
        metrics = VisionMetrics(
            brightness=80.0,
            contrast=20.0,
            blur_score=80.0,
            dust_score=45.0,
            edge_density=0.04,
        )

        result = classify_detection(
            RoboflowPrediction(visibility_status="critical_visibility", confidence=0.92),
            metrics,
        )

        self.assertEqual(result.visibility_status, "critical_visibility")
        self.assertEqual(result.risk_level, "high")
        self.assertEqual(result.model_provider, "roboflow")
        self.assertEqual(result.confidence, 0.92)

    def test_high_dust_score_takes_high_risk_priority(self):
        metrics = VisionMetrics(
            brightness=90.0,
            contrast=12.0,
            blur_score=10.0,
            dust_score=88.0,
            edge_density=0.01,
        )

        result = classify_detection(
            RoboflowPrediction(visibility_status="dusty_or_smoky", confidence=0.80),
            metrics,
        )

        self.assertEqual(result.visibility_status, "dusty_or_smoky")
        self.assertEqual(result.risk_level, "high")

    def test_fallback_heuristics_classify_low_light_when_roboflow_missing(self):
        metrics = VisionMetrics(
            brightness=35.0,
            contrast=30.0,
            blur_score=130.0,
            dust_score=35.0,
            edge_density=0.08,
        )

        result = classify_with_heuristics(metrics)

        self.assertEqual(result.visibility_status, "low_light")
        self.assertEqual(result.risk_level, "medium")
        self.assertEqual(result.model_provider, "opencv-fallback")


class PayloadTest(unittest.TestCase):
    def test_build_detection_payload_uses_backend_json_contract(self):
        metrics = VisionMetrics(
            brightness=42.5,
            contrast=18.7,
            blur_score=120.3,
            dust_score=71.2,
            edge_density=0.14,
        )
        result = classify_detection(
            RoboflowPrediction(visibility_status="dusty_or_smoky", confidence=0.91),
            metrics,
        )
        captured_at = datetime(2026, 5, 30, 15, 30, tzinfo=timezone.utc)

        payload = build_detection_payload(
            device_id="lunar-dust-camera-01",
            result=result,
            frame_source="webcam",
            captured_at=captured_at,
            image_path="snapshots/high-risk.jpg",
        )

        self.assertEqual(payload["deviceId"], "lunar-dust-camera-01")
        self.assertEqual(payload["visibilityStatus"], "dusty_or_smoky")
        self.assertEqual(payload["riskLevel"], "medium")
        self.assertEqual(payload["confidence"], 0.91)
        self.assertEqual(payload["brightness"], 42.5)
        self.assertEqual(payload["contrast"], 18.7)
        self.assertEqual(payload["blurScore"], 120.3)
        self.assertEqual(payload["dustScore"], 71.2)
        self.assertEqual(payload["edgeDensity"], 0.14)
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
