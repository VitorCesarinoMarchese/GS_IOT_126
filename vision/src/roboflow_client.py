"""Cliente da API hospedada do Roboflow para classificação Fire/Smoke/None."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import cv2
import requests

from src.classifier import (
    HAZARD_FIRE,
    HAZARD_SMOKE,
    HAZARD_SMOKE_AND_FIRE,
    RoboflowPrediction,
    normalize_hazard_status,
    normalize_score,
)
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
    class_scores = extract_class_scores(data)

    if "top" in data:
        return build_prediction(
            hazard_status=str(data["top"]),
            confidence=float(data.get("confidence", data.get("top_confidence", score_for_class(class_scores, str(data["top"]))))),
            class_scores=class_scores,
        )

    if class_scores:
        best_class, best_score = max(class_scores.items(), key=lambda item: item[1])
        return build_prediction(best_class, best_score / 100.0, class_scores)

    if "class" in data:
        return build_prediction(
            hazard_status=str(data["class"]),
            confidence=float(data.get("confidence", 0.0)),
            class_scores=class_scores,
        )

    raise RuntimeError(f"could not parse Roboflow response: {data}")


def build_prediction(hazard_status: str, confidence: float, class_scores: dict[str, float]) -> RoboflowPrediction:
    smoke_confidence, fire_confidence = smoke_fire_signals(class_scores)

    if smoke_confidence is None and fire_confidence is None:
        smoke_confidence, fire_confidence = fallback_signals_from_top_class(hazard_status, confidence)

    return RoboflowPrediction(
        hazard_status=hazard_status,
        confidence=confidence,
        smoke_confidence=smoke_confidence,
        fire_confidence=fire_confidence,
    )


def extract_class_scores(data: dict[str, Any]) -> dict[str, float]:
    predictions = data.get("predictions")
    scores: dict[str, float] = {}

    if isinstance(predictions, dict):
        for class_name, value in predictions.items():
            scores[str(class_name)] = max(scores.get(str(class_name), 0.0), score_from_value(value))

    if isinstance(predictions, list):
        for item in predictions:
            if not isinstance(item, dict):
                continue
            class_name = item.get("class", item.get("label"))
            if not class_name:
                continue
            scores[str(class_name)] = max(scores.get(str(class_name), 0.0), score_from_value(item))

    return scores


def score_from_value(value: Any) -> float:
    if isinstance(value, dict):
        value = value.get("confidence", value.get("score", 0.0))
    return normalize_score(float(value))


def smoke_fire_signals(class_scores: dict[str, float]) -> tuple[float | None, float | None]:
    smoke_confidence: float | None = None
    fire_confidence: float | None = None

    for class_name, score in class_scores.items():
        normalized_status = normalize_hazard_status(class_name)
        if normalized_status == HAZARD_SMOKE:
            smoke_confidence = max(smoke_confidence or 0.0, score)
        elif normalized_status == HAZARD_FIRE:
            fire_confidence = max(fire_confidence or 0.0, score)
        elif normalized_status == HAZARD_SMOKE_AND_FIRE:
            smoke_confidence = max(smoke_confidence or 0.0, score)
            fire_confidence = max(fire_confidence or 0.0, score)

    return smoke_confidence, fire_confidence


def fallback_signals_from_top_class(hazard_status: str, confidence: float) -> tuple[float, float]:
    confidence_score = normalize_score(confidence)
    normalized_status = normalize_hazard_status(hazard_status)

    if normalized_status == HAZARD_SMOKE:
        return confidence_score, 0.0
    if normalized_status == HAZARD_FIRE:
        return 0.0, confidence_score
    if normalized_status == HAZARD_SMOKE_AND_FIRE:
        return confidence_score, confidence_score
    return 0.0, 0.0


def score_for_class(class_scores: dict[str, float], hazard_status: str) -> float:
    for class_name, score in class_scores.items():
        if normalize_hazard_status(class_name) == normalize_hazard_status(hazard_status):
            return score / 100.0
    return 0.0
