import unittest
from pathlib import Path

import numpy as np

from src.classifier import RoboflowPrediction
from src.config import AppConfig, RoboflowConfig
from src.detector import VisionDetector


class FakeRoboflowClient:
    def __init__(self, prediction: RoboflowPrediction):
        self.prediction = prediction

    def predict(self, frame):
        return self.prediction


class DetectorPipelineTest(unittest.TestCase):
    def test_process_frame_blocks_high_alert_until_prediction_is_stable(self):
        detector = VisionDetector(test_config())
        detector.roboflow_client = FakeRoboflowClient(
            RoboflowPrediction(hazard_status="Smoke and Fire", confidence=0.90, smoke_confidence=75.0, fire_confidence=70.0)
        )
        frame = np.zeros((24, 24, 3), dtype=np.uint8)

        first_payload, _ = detector.process_frame(frame)
        second_payload, _ = detector.process_frame(frame)
        third_payload, _ = detector.process_frame(frame)

        self.assertEqual(first_payload["hazardStatus"], "None")
        self.assertEqual(first_payload["riskLevel"], "low")
        self.assertEqual(second_payload["riskLevel"], "low")
        self.assertEqual(third_payload["hazardStatus"], "Smoke and Fire")
        self.assertEqual(third_payload["riskLevel"], "high")

    def test_process_frame_keeps_normal_room_scores_low(self):
        detector = VisionDetector(test_config())
        detector.roboflow_client = FakeRoboflowClient(
            RoboflowPrediction(hazard_status="Smoke and Fire", confidence=0.90, smoke_confidence=45.0, fire_confidence=15.0)
        )
        frame = np.zeros((24, 24, 3), dtype=np.uint8)

        payload, _ = detector.process_frame(frame)

        self.assertEqual(payload["hazardStatus"], "None")
        self.assertEqual(payload["riskLevel"], "low")


def test_config() -> AppConfig:
    return AppConfig(
        backend_url="http://localhost:8080",
        device_id="lunar-fire-camera-01",
        frame_source="webcam",
        capture_source=0,
        send_interval_seconds=3.0,
        snapshot_dir=Path("snapshots"),
        save_high_risk_snapshots=False,
        allow_opencv_fallback=True,
        roboflow=RoboflowConfig(
            api_key="test-key",
            model_id="test-model",
            model_version="1",
            inference_url="https://classify.roboflow.com",
        ),
    )


if __name__ == "__main__":
    unittest.main()
