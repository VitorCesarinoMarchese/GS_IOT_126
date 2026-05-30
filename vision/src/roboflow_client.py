"""Roboflow hosted API client.

This module intentionally keeps credentials in environment-driven config and never
hardcodes secrets. It supports a configurable ROBOFLOW_INFERENCE_URL so the same
code can call Roboflow hosted inference or a compatible local gateway.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import cv2
import requests

from src.classifier import RoboflowPrediction
from src.config import RoboflowConfig


class MissingRoboflowConfig(RuntimeError):
    pass


@dataclass
class RoboflowClient:
    config: RoboflowConfig
    timeout_seconds: float = 10.0

    def __post_init__(self) -> None:
        if not self.config.is_complete():
            raise MissingRoboflowConfig(self.config.missing_message())

    def predict(self, frame) -> RoboflowPrediction:
        ok, encoded = cv2.imencode(".jpg", frame)
        if not ok:
            raise RuntimeError("could not encode frame for Roboflow")

        response = requests.post(
            self._prediction_url(),
            params={"api_key": self.config.api_key},
            files={"file": ("frame.jpg", encoded.tobytes(), "image/jpeg")},
            timeout=self.timeout_seconds,
        )
        response.raise_for_status()
        return parse_prediction(response.json())

    def _prediction_url(self) -> str:
        base = str(self.config.inference_url).rstrip("/")
        model_id = str(self.config.model_id).strip("/")
        version = str(self.config.model_version).strip("/")

        if "{model_id}" in base or "{model_version}" in base:
            return base.format(model_id=model_id, model_version=version)
        if base.endswith(f"/{model_id}/{version}"):
            return base
        return f"{base}/{model_id}/{version}"


def parse_prediction(data: dict[str, Any]) -> RoboflowPrediction:
    """Parse common Roboflow classification response shapes."""
    if "top" in data:
        return RoboflowPrediction(
            visibility_status=str(data["top"]),
            confidence=float(data.get("confidence", data.get("top_confidence", 0.0))),
        )

    predictions = data.get("predictions")
    if isinstance(predictions, dict):
        # Some classification responses use {"class": {"confidence": ...}}.
        best_class = None
        best_confidence = -1.0
        for class_name, value in predictions.items():
            confidence = float(value.get("confidence", value) if isinstance(value, dict) else value)
            if confidence > best_confidence:
                best_class = class_name
                best_confidence = confidence
        if best_class is not None:
            return RoboflowPrediction(str(best_class), best_confidence)

    if isinstance(predictions, list) and predictions:
        best = max(predictions, key=lambda item: float(item.get("confidence", 0.0)))
        return RoboflowPrediction(
            visibility_status=str(best.get("class", best.get("label", ""))),
            confidence=float(best.get("confidence", 0.0)),
        )

    if "class" in data:
        return RoboflowPrediction(str(data["class"]), float(data.get("confidence", 0.0)))

    raise RuntimeError(f"could not parse Roboflow response: {data}")
