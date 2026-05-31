"""Camada de decisão segura para alertas LunarFire Watch.

Roboflow é tratado como sinal bruto de confiança. Esta camada aplica limiares,
suavização temporal e confirmação de estabilidade antes de liberar alertas altos.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass

HAZARD_FIRE = "Fire"
HAZARD_SMOKE = "Smoke"
HAZARD_NONE = "None"
HAZARD_SMOKE_AND_FIRE = "Smoke and Fire"

RISK_LOW = "low"
RISK_MEDIUM = "medium"
RISK_HIGH = "high"
RISK_CRITICAL = "critical"

RISKY_LEVELS = {RISK_HIGH, RISK_CRITICAL}


@dataclass(frozen=True)
class LunarFireDecision:
    raw_smoke_score: float
    raw_fire_score: float
    smoothed_smoke_score: float
    smoothed_fire_score: float
    classified_hazard_status: str
    classified_risk_level: str
    final_hazard_status: str
    final_risk_level: str


def classify_lunarfire(smoke: float, fire: float) -> tuple[str, str]:
    """Classifica risco a partir de scores Roboflow em escala 0-100."""
    smoke = clamp_score(smoke)
    fire = clamp_score(fire)

    if max(smoke, fire) < 60.0:
        return HAZARD_NONE, RISK_LOW

    if fire >= 80.0 or smoke >= 85.0:
        return HAZARD_SMOKE_AND_FIRE, RISK_CRITICAL

    if fire >= 65.0 and smoke >= 70.0:
        return HAZARD_SMOKE_AND_FIRE, RISK_HIGH

    if fire >= 65.0:
        return HAZARD_FIRE, RISK_HIGH

    if smoke >= 70.0:
        return HAZARD_SMOKE, RISK_MEDIUM

    return HAZARD_NONE, RISK_LOW


class LunarFireDecisionEngine:
    """Suaviza scores e exige estabilidade para alertas high/critical."""

    def __init__(self, *, smoothing_window: int = 10, alert_window: int = 5, stable_alert_count: int = 3):
        if smoothing_window <= 0:
            raise ValueError("smoothing_window must be positive")
        if alert_window <= 0:
            raise ValueError("alert_window must be positive")
        if stable_alert_count <= 0:
            raise ValueError("stable_alert_count must be positive")

        self.smoke_history = deque(maxlen=smoothing_window)
        self.fire_history = deque(maxlen=smoothing_window)
        self.classification_history = deque(maxlen=alert_window)
        self.stable_alert_count = stable_alert_count

    def process(self, *, smoke: float, fire: float) -> LunarFireDecision:
        raw_smoke = clamp_score(smoke)
        raw_fire = clamp_score(fire)

        self.smoke_history.append(raw_smoke)
        self.fire_history.append(raw_fire)

        smoothed_smoke = average(self.smoke_history)
        smoothed_fire = average(self.fire_history)
        classified_status, classified_risk = classify_lunarfire(smoothed_smoke, smoothed_fire)

        self.classification_history.append((classified_status, classified_risk))
        final_status, final_risk = self._stable_or_safe_result(classified_status, classified_risk)

        return LunarFireDecision(
            raw_smoke_score=round(raw_smoke, 2),
            raw_fire_score=round(raw_fire, 2),
            smoothed_smoke_score=round(smoothed_smoke, 2),
            smoothed_fire_score=round(smoothed_fire, 2),
            classified_hazard_status=classified_status,
            classified_risk_level=classified_risk,
            final_hazard_status=final_status,
            final_risk_level=final_risk,
        )

    def _stable_or_safe_result(self, hazard_status: str, risk_level: str) -> tuple[str, str]:
        if risk_level not in RISKY_LEVELS:
            return hazard_status, risk_level

        same_risky_count = sum(
            1
            for previous_status, previous_risk in self.classification_history
            if previous_status == hazard_status and previous_risk == risk_level
        )
        if same_risky_count >= self.stable_alert_count:
            return hazard_status, risk_level
        return HAZARD_NONE, RISK_LOW


def backend_risk_level(risk_level: str) -> str:
    """Mantém o contrato REST atual, que aceita apenas low/medium/high."""
    return RISK_HIGH if risk_level == RISK_CRITICAL else risk_level


def clamp_score(value: float) -> float:
    return max(0.0, min(100.0, float(value)))


def average(values) -> float:
    return sum(values) / len(values)
