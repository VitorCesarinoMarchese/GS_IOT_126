"""Environment configuration for the LunarDust Detector vision module."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

REQUIRED_ROBOFLOW_ENV = [
    "ROBOFLOW_API_KEY",
    "ROBOFLOW_MODEL_ID",
    "ROBOFLOW_MODEL_VERSION",
    "ROBOFLOW_INFERENCE_URL",
]


@dataclass(frozen=True)
class RoboflowConfig:
    api_key: str | None
    model_id: str | None
    model_version: str | None
    inference_url: str | None

    @classmethod
    def from_env(cls) -> "RoboflowConfig":
        return cls(
            api_key=os.getenv("ROBOFLOW_API_KEY"),
            model_id=os.getenv("ROBOFLOW_MODEL_ID"),
            model_version=os.getenv("ROBOFLOW_MODEL_VERSION"),
            inference_url=os.getenv("ROBOFLOW_INFERENCE_URL"),
        )

    def missing_fields(self) -> list[str]:
        values = {
            "ROBOFLOW_API_KEY": self.api_key,
            "ROBOFLOW_MODEL_ID": self.model_id,
            "ROBOFLOW_MODEL_VERSION": self.model_version,
            "ROBOFLOW_INFERENCE_URL": self.inference_url,
        }
        return [name for name in REQUIRED_ROBOFLOW_ENV if not values[name]]

    def is_complete(self) -> bool:
        return not self.missing_fields()

    def missing_message(self) -> str:
        missing = self.missing_fields()
        if not missing:
            return "Roboflow configuration is complete."
        return "Missing Roboflow configuration: " + ", ".join(missing)


@dataclass(frozen=True)
class AppConfig:
    backend_url: str
    device_id: str
    frame_source: str
    capture_source: str | int
    send_interval_seconds: float
    snapshot_dir: Path
    save_high_risk_snapshots: bool
    allow_opencv_fallback: bool
    roboflow: RoboflowConfig

    @classmethod
    def from_env(cls) -> "AppConfig":
        capture_source = os.getenv("VISION_SOURCE", "0")
        parsed_source: str | int = int(capture_source) if capture_source.isdigit() else capture_source
        return cls(
            backend_url=os.getenv("BACKEND_URL", "http://localhost:8080"),
            device_id=os.getenv("DEVICE_ID", "lunar-dust-camera-01"),
            frame_source=os.getenv("FRAME_SOURCE", "webcam"),
            capture_source=parsed_source,
            send_interval_seconds=float(os.getenv("SEND_INTERVAL_SECONDS", "3")),
            snapshot_dir=Path(os.getenv("SNAPSHOT_DIR", "snapshots")),
            save_high_risk_snapshots=parse_bool(os.getenv("SAVE_HIGH_RISK_SNAPSHOTS", "true")),
            allow_opencv_fallback=parse_bool(os.getenv("ALLOW_OPENCV_FALLBACK", "true")),
            roboflow=RoboflowConfig.from_env(),
        )


def parse_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}
