"""Loop de processamento do LunarFire Watch."""

from __future__ import annotations

import time
from datetime import datetime, timezone
from pathlib import Path

import cv2

from src.camera import FrameCapture
from src.classifier import DetectionResult, classify_detection, classify_with_heuristics
from src.decision import LunarFireDecisionEngine
from src.config import AppConfig
from src.opencv_metrics import calculate_metrics
from src.payload import build_detection_payload
from src.roboflow_client import MissingRoboflowConfig, RoboflowClient
from src.sender import DetectionSender


class VisionDetector:
    def __init__(self, config: AppConfig):
        self.config = config
        self.sender = DetectionSender(config.backend_url)
        self.roboflow_client: RoboflowClient | None = None
        self.decision_engine = LunarFireDecisionEngine()
        self.last_detection_result: DetectionResult | None = None
        self.last_sent_at = 0.0

        try:
            self.roboflow_client = RoboflowClient(config.roboflow)
        except MissingRoboflowConfig as exc:
            if not config.allow_opencv_fallback:
                raise
            print(f"[LunarFire Watch] {exc}. Using OpenCV fallback until Roboflow is configured.")

    def process_frame(self, frame) -> tuple[dict, str | None]:
        metrics = calculate_metrics(frame)
        prediction = None

        if self.roboflow_client is not None:
            try:
                prediction = self.roboflow_client.predict(frame)
            except Exception as exc:  # graceful temporary fallback for demos
                if not self.config.allow_opencv_fallback:
                    raise
                print(f"[LunarFire Watch] Roboflow unavailable: {exc}. Using OpenCV fallback.")

        result = classify_detection(prediction, metrics, self.decision_engine) if prediction else classify_with_heuristics(metrics)
        self.last_detection_result = result
        image_path = None
        if result.risk_level == "high" and self.config.save_high_risk_snapshots:
            image_path = self.save_snapshot(frame)

        payload = build_detection_payload(
            device_id=self.config.device_id,
            result=result,
            frame_source=self.config.frame_source,
            captured_at=datetime.now(timezone.utc),
            image_path=image_path,
        )
        return payload, image_path

    def should_send(self, payload: dict) -> bool:
        if payload.get("riskLevel") == "high":
            return True
        elapsed = time.monotonic() - self.last_sent_at
        return elapsed >= self.config.send_interval_seconds

    def mark_sent(self) -> None:
        self.last_sent_at = time.monotonic()

    def send_payload(self, payload: dict) -> None:
        self.sender.send(payload)
        self.mark_sent()
        result = self.last_detection_result
        if result is None:
            print(
                "[LunarFire Watch] sent",
                payload["hazardStatus"],
                payload["riskLevel"],
                f"smoke={payload['smokeScore']}",
                f"fire={payload['fireScore']}",
            )
            return

        print(
            "[LunarFire Watch]",
            f"raw smoke={result.raw_smoke_score:.2f}",
            f"fire={result.raw_fire_score:.2f}",
            f"smooth_smoke={result.smoothed_smoke_score:.2f}",
            f"smooth_fire={result.smoothed_fire_score:.2f}",
            f"classified={result.classified_hazard_status} {result.classified_risk_level}",
            f"sent={payload['hazardStatus']} {payload['riskLevel']}",
        )

    def save_snapshot(self, frame) -> str:
        self.config.snapshot_dir.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d-%H%M%S")
        filename = f"high-risk-fire-smoke-{timestamp}.jpg"
        path = self.config.snapshot_dir / filename
        cv2.imwrite(str(path), frame)
        return str(Path(self.config.snapshot_dir.name) / filename)

    def run(self) -> None:
        with FrameCapture(self.config.capture_source) as capture:
            while True:
                frame = capture.read()
                if frame is None:
                    print("[LunarFire Watch] no more frames from source")
                    break

                payload, _ = self.process_frame(frame)
                if self.should_send(payload):
                    self.send_payload(payload)

                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
