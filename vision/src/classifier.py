"""Combine Roboflow predictions with OpenCV metrics for risk classification."""

from __future__ import annotations

from dataclasses import dataclass

from src.opencv_metrics import VisionMetrics

ALLOWED_VISIBILITY_STATUSES = {
    "clear",
    "low_light",
    "dusty_or_smoky",
    "critical_visibility",
}

ALLOWED_RISK_LEVELS = {"low", "medium", "high"}


@dataclass(frozen=True)
class RoboflowPrediction:
    visibility_status: str
    confidence: float


@dataclass(frozen=True)
class DetectionResult:
    visibility_status: str
    risk_level: str
    confidence: float
    metrics: VisionMetrics
    model_provider: str


def classify_detection(
    prediction: RoboflowPrediction | None,
    metrics: VisionMetrics,
) -> DetectionResult:
    """Use Roboflow as the primary classifier and OpenCV for risk explanation."""
    if prediction and prediction.visibility_status in ALLOWED_VISIBILITY_STATUSES:
        visibility_status = prediction.visibility_status
        confidence = normalize_confidence(prediction.confidence)
        provider = "roboflow"
    else:
        return classify_with_heuristics(metrics)

    risk_level = determine_risk_level(visibility_status, confidence, metrics)
    return DetectionResult(
        visibility_status=visibility_status,
        risk_level=risk_level,
        confidence=confidence,
        metrics=metrics,
        model_provider=provider,
    )


def classify_with_heuristics(metrics: VisionMetrics) -> DetectionResult:
    """Temporary fallback when Roboflow credentials or service are unavailable."""
    visibility_status = heuristic_visibility_status(metrics)
    risk_level = determine_risk_level(visibility_status, 0.0, metrics)
    return DetectionResult(
        visibility_status=visibility_status,
        risk_level=risk_level,
        confidence=0.0,
        metrics=metrics,
        model_provider="opencv-fallback",
    )


def heuristic_visibility_status(metrics: VisionMetrics) -> str:
    if metrics.dust_score >= 85.0 or metrics.brightness <= 25.0 or metrics.contrast <= 8.0:
        return "critical_visibility"
    if metrics.brightness < 45.0:
        return "low_light"
    if metrics.dust_score >= 45.0 or metrics.edge_density < 0.03 or metrics.contrast < 20.0:
        return "dusty_or_smoky"
    return "clear"


def determine_risk_level(status: str, confidence: float, metrics: VisionMetrics) -> str:
    """Return low, medium, or high; high risk always takes priority."""
    if (
        (status == "critical_visibility" and confidence >= 0.65)
        or metrics.dust_score >= 80.0
        or metrics.brightness <= 25.0
        or metrics.contrast <= 8.0
    ):
        return "high"

    if (
        status in {"low_light", "dusty_or_smoky", "critical_visibility"}
        or metrics.dust_score >= 40.0
        or metrics.brightness < 60.0
        or metrics.contrast < 25.0
    ):
        return "medium"

    return "low"


def normalize_confidence(value: float) -> float:
    if value > 1.0:
        value = value / 100.0
    return round(max(0.0, min(1.0, value)), 4)
