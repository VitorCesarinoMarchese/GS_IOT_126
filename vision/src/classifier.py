"""Combina Roboflow com métricas OpenCV para classificar fogo/fumaça."""

from __future__ import annotations

from dataclasses import dataclass

from src.opencv_metrics import VisionMetrics

HAZARD_FIRE = "Fire"
HAZARD_SMOKE = "Smoke"
HAZARD_NONE = "None"
HAZARD_SMOKE_AND_FIRE = "Smoke and Fire"

ALLOWED_HAZARD_STATUSES = {
    HAZARD_FIRE,
    HAZARD_SMOKE,
    HAZARD_NONE,
    HAZARD_SMOKE_AND_FIRE,
}

ALLOWED_RISK_LEVELS = {"low", "medium", "high"}
FIRE_VISUAL_EVIDENCE_THRESHOLD = 10.0
SMOKE_VISUAL_EVIDENCE_THRESHOLD = 45.0


@dataclass(frozen=True)
class RoboflowPrediction:
    hazard_status: str
    confidence: float


@dataclass(frozen=True)
class DetectionResult:
    hazard_status: str
    risk_level: str
    confidence: float
    metrics: VisionMetrics
    model_provider: str


def classify_detection(
    prediction: RoboflowPrediction | None,
    metrics: VisionMetrics,
) -> DetectionResult:
    """Usa Roboflow como classificador principal e OpenCV para explicar risco."""
    normalized_status = normalize_hazard_status(prediction.hazard_status) if prediction else None
    if prediction and normalized_status in ALLOWED_HAZARD_STATUSES:
        hazard_status = apply_opencv_sanity_check(normalized_status, metrics)
        confidence = normalize_confidence(prediction.confidence)
        provider = "roboflow"
    else:
        return classify_with_heuristics(metrics)

    risk_level = determine_risk_level(hazard_status, metrics)
    return DetectionResult(
        hazard_status=hazard_status,
        risk_level=risk_level,
        confidence=confidence,
        metrics=metrics,
        model_provider=provider,
    )


def apply_opencv_sanity_check(status: str, metrics: VisionMetrics) -> str:
    """Remove fire classes when OpenCV sees no visual evidence of flames."""
    if metrics.fire_score >= FIRE_VISUAL_EVIDENCE_THRESHOLD:
        return status

    if status == HAZARD_FIRE:
        return HAZARD_NONE

    if status == HAZARD_SMOKE_AND_FIRE:
        if metrics.smoke_score >= SMOKE_VISUAL_EVIDENCE_THRESHOLD:
            return HAZARD_SMOKE
        return HAZARD_NONE

    return status


def classify_with_heuristics(metrics: VisionMetrics) -> DetectionResult:
    """Fallback temporário quando Roboflow não está configurado ou disponível."""
    hazard_status = heuristic_hazard_status(metrics)
    risk_level = determine_risk_level(hazard_status, metrics)
    return DetectionResult(
        hazard_status=hazard_status,
        risk_level=risk_level,
        confidence=0.0,
        metrics=metrics,
        model_provider="opencv-fallback",
    )


def heuristic_hazard_status(metrics: VisionMetrics) -> str:
    if metrics.fire_score >= 70.0 and metrics.smoke_score >= 45.0:
        return HAZARD_SMOKE_AND_FIRE
    if metrics.fire_score >= 70.0:
        return HAZARD_FIRE
    if metrics.smoke_score >= 45.0:
        return HAZARD_SMOKE
    return HAZARD_NONE


def determine_risk_level(status: str, metrics: VisionMetrics) -> str:
    """Retorna low, medium ou high; alto risco sempre tem prioridade."""
    if status in {HAZARD_FIRE, HAZARD_SMOKE_AND_FIRE} or metrics.fire_score >= 70.0 or metrics.smoke_score >= 85.0:
        return "high"

    if status == HAZARD_SMOKE or metrics.smoke_score >= 45.0 or metrics.fire_score >= 35.0:
        return "medium"

    return "low"


def normalize_hazard_status(value: str) -> str | None:
    normalized = value.strip().lower().replace("_", " ").replace("-", " ")
    normalized = " ".join(normalized.split())

    if normalized == "fire":
        return HAZARD_FIRE
    if normalized == "smoke":
        return HAZARD_SMOKE
    if normalized in {"none", "normal", "no fire", "no smoke", "no fire or smoke"}:
        return HAZARD_NONE
    if normalized in {"smoke and fire", "fire and smoke", "smoke fire", "fire smoke"}:
        return HAZARD_SMOKE_AND_FIRE
    return None


def normalize_confidence(value: float) -> float:
    if value > 1.0:
        value = value / 100.0
    return round(max(0.0, min(1.0, value)), 4)
