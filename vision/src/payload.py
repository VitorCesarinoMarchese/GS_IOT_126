"""Monta payloads para eventos de fogo/fumaça enviados ao backend."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from src.classifier import DetectionResult


def build_detection_payload(
    *,
    device_id: str,
    result: DetectionResult,
    frame_source: str,
    captured_at: datetime | None = None,
    image_path: str | None = None,
) -> dict[str, Any]:
    captured_at = captured_at or datetime.now(timezone.utc)
    if captured_at.tzinfo is None:
        captured_at = captured_at.replace(tzinfo=timezone.utc)

    metrics = result.metrics
    payload: dict[str, Any] = {
        "deviceId": device_id,
        "hazardStatus": result.hazard_status,
        "riskLevel": result.risk_level,
        "confidence": result.confidence,
        "brightness": metrics.brightness,
        "contrast": metrics.contrast,
        "blurScore": metrics.blur_score,
        "smokeScore": metrics.smoke_score,
        "fireScore": metrics.fire_score,
        "redOrangeRatio": metrics.red_orange_ratio,
        "edgeDensity": metrics.edge_density,
        "frameSource": frame_source,
        "modelProvider": result.model_provider,
        "capturedAt": format_rfc3339_z(captured_at),
    }
    if image_path:
        payload["imagePath"] = image_path
    return payload


def format_rfc3339_z(value: datetime) -> str:
    return value.astimezone(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
