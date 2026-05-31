"""Combina Roboflow com métricas OpenCV para classificar fogo/fumaça."""

from __future__ import annotations

from dataclasses import dataclass

from src.decision import LunarFireDecision, LunarFireDecisionEngine, backend_risk_level, classify_lunarfire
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


@dataclass(frozen=True)
class RoboflowPrediction:
    hazard_status: str
    confidence: float
    smoke_confidence: float | None = None
    fire_confidence: float | None = None


@dataclass(frozen=True)
class DetectionResult:
    hazard_status: str
    risk_level: str
    confidence: float
    metrics: VisionMetrics
    model_provider: str
    raw_smoke_score: float
    raw_fire_score: float
    smoothed_smoke_score: float
    smoothed_fire_score: float
    classified_hazard_status: str
    classified_risk_level: str


def classify_detection(
    prediction: RoboflowPrediction | None,
    metrics: VisionMetrics,
    decision_engine: LunarFireDecisionEngine | None = None,
) -> DetectionResult:
    """Usa Roboflow como sinal bruto e aplica decisão segura antes do alerta."""
    normalized_status = normalize_hazard_status(prediction.hazard_status) if prediction else None
    if not prediction or normalized_status not in ALLOWED_HAZARD_STATUSES:
        return classify_with_heuristics(metrics)

    raw_smoke_score, raw_fire_score = roboflow_signal_scores(prediction)
    decision = make_lunarfire_decision(raw_smoke_score, raw_fire_score, decision_engine)

    return DetectionResult(
        hazard_status=decision.final_hazard_status,
        risk_level=backend_risk_level(decision.final_risk_level),
        confidence=normalize_confidence(prediction.confidence),
        metrics=metrics,
        model_provider="roboflow",
        raw_smoke_score=decision.raw_smoke_score,
        raw_fire_score=decision.raw_fire_score,
        smoothed_smoke_score=decision.smoothed_smoke_score,
        smoothed_fire_score=decision.smoothed_fire_score,
        classified_hazard_status=decision.classified_hazard_status,
        classified_risk_level=decision.classified_risk_level,
    )


def make_lunarfire_decision(
    raw_smoke_score: float,
    raw_fire_score: float,
    decision_engine: LunarFireDecisionEngine | None,
) -> LunarFireDecision:
    if decision_engine is not None:
        return decision_engine.process(smoke=raw_smoke_score, fire=raw_fire_score)

    classified_status, classified_risk = classify_lunarfire(raw_smoke_score, raw_fire_score)
    return LunarFireDecision(
        raw_smoke_score=round(raw_smoke_score, 2),
        raw_fire_score=round(raw_fire_score, 2),
        smoothed_smoke_score=round(raw_smoke_score, 2),
        smoothed_fire_score=round(raw_fire_score, 2),
        classified_hazard_status=classified_status,
        classified_risk_level=classified_risk,
        final_hazard_status=classified_status,
        final_risk_level=classified_risk,
    )


def roboflow_signal_scores(prediction: RoboflowPrediction) -> tuple[float, float]:
    if prediction.smoke_confidence is not None or prediction.fire_confidence is not None:
        return normalize_score(prediction.smoke_confidence or 0.0), normalize_score(prediction.fire_confidence or 0.0)

    confidence_score = normalize_confidence(prediction.confidence) * 100.0
    normalized_status = normalize_hazard_status(prediction.hazard_status)

    if normalized_status == HAZARD_FIRE:
        return 0.0, confidence_score
    if normalized_status == HAZARD_SMOKE:
        return confidence_score, 0.0
    if normalized_status == HAZARD_SMOKE_AND_FIRE:
        return confidence_score, confidence_score
    return 0.0, 0.0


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
        raw_smoke_score=metrics.smoke_score,
        raw_fire_score=metrics.fire_score,
        smoothed_smoke_score=metrics.smoke_score,
        smoothed_fire_score=metrics.fire_score,
        classified_hazard_status=hazard_status,
        classified_risk_level=risk_level,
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


def normalize_score(value: float) -> float:
    value = float(value)
    if 0.0 <= value <= 1.0:
        value *= 100.0
    return round(max(0.0, min(100.0, value)), 2)
