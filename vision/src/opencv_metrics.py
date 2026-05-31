"""Métricas explicáveis com OpenCV para o LunarFire Watch.

As fórmulas são simples para facilitar a apresentação acadêmica:
- brightness: média em escala de cinza (0 escuro, 255 claro)
- contrast: desvio padrão dos pixels em escala de cinza
- blur_score: variância do Laplaciano
- edge_density: porcentagem de pixels de borda pelo Canny
- red_orange_ratio: proporção de pixels vermelho/laranja em HSV
- fire_score: risco visual de fogo baseado em cor vermelho/laranja e brilho
- smoke_score: risco visual de fumaça baseado em baixo contraste, baixa densidade
  de bordas, pixels acinzentados e desfoque
"""

from __future__ import annotations

from dataclasses import dataclass

import cv2
import numpy as np


@dataclass(frozen=True)
class VisionMetrics:
    brightness: float
    contrast: float
    blur_score: float
    smoke_score: float
    fire_score: float
    red_orange_ratio: float
    edge_density: float


def calculate_metrics(frame: np.ndarray) -> VisionMetrics:
    """Calcula métricas explicáveis para um frame BGR ou em escala de cinza."""
    gray = to_gray(frame)

    brightness = float(np.mean(gray))
    contrast = float(np.std(gray))
    blur_score = float(cv2.Laplacian(gray, cv2.CV_64F).var())

    edges = cv2.Canny(gray, 50, 150)
    edge_density = float(np.count_nonzero(edges) / edges.size)

    red_orange_ratio = calculate_red_orange_ratio(frame)
    gray_haze_ratio = calculate_gray_haze_ratio(frame)
    fire_score = calculate_fire_score(
        brightness=brightness,
        red_orange_ratio=red_orange_ratio,
    )
    smoke_score = calculate_smoke_score(
        contrast=contrast,
        blur_score=blur_score,
        edge_density=edge_density,
        gray_haze_ratio=gray_haze_ratio,
    )

    return VisionMetrics(
        brightness=round(brightness, 2),
        contrast=round(contrast, 2),
        blur_score=round(blur_score, 2),
        smoke_score=round(smoke_score, 2),
        fire_score=round(fire_score, 2),
        red_orange_ratio=round(red_orange_ratio, 4),
        edge_density=round(edge_density, 4),
    )


def to_gray(frame: np.ndarray) -> np.ndarray:
    if frame is None or frame.size == 0:
        raise ValueError("frame must be a non-empty image")
    if len(frame.shape) == 2:
        return frame
    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


def to_hsv(frame: np.ndarray) -> np.ndarray:
    if len(frame.shape) == 2:
        frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)
    return cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)


def calculate_red_orange_ratio(frame: np.ndarray) -> float:
    """Calcula a proporção de pixels com cor típica de fogo."""
    hsv = to_hsv(frame)
    hue = hsv[:, :, 0]
    saturation = hsv[:, :, 1]
    value = hsv[:, :, 2]

    red_orange_mask = (
        (((hue <= 12) | ((hue >= 170) & (hue <= 180)) | ((hue >= 13) & (hue <= 35)))
        & (saturation >= 80)
        & (value >= 100))
    )
    return float(np.count_nonzero(red_orange_mask) / red_orange_mask.size)


def calculate_gray_haze_ratio(frame: np.ndarray) -> float:
    """Calcula a proporção de pixels acinzentados típicos de fumaça/névoa."""
    hsv = to_hsv(frame)
    saturation = hsv[:, :, 1]
    value = hsv[:, :, 2]
    gray_mask = (saturation <= 45) & (value >= 50) & (value <= 235)
    return float(np.count_nonzero(gray_mask) / gray_mask.size)


def calculate_fire_score(*, brightness: float, red_orange_ratio: float) -> float:
    """Estima risco visual de fogo em escala 0-100."""
    color_risk = clamp(red_orange_ratio / 0.20)
    brightness_risk = clamp((brightness - 80.0) / 120.0)
    score = 100.0 * color_risk * (0.85 + 0.15 * brightness_risk)
    return clamp(score / 100.0) * 100.0


def calculate_smoke_score(
    *,
    contrast: float,
    blur_score: float,
    edge_density: float,
    gray_haze_ratio: float,
) -> float:
    """Estima risco visual de fumaça em escala 0-100."""
    low_contrast_risk = clamp((60.0 - contrast) / 60.0)
    low_edge_risk = clamp((0.12 - edge_density) / 0.12)
    blur_risk = clamp((120.0 - blur_score) / 120.0)
    haze_risk = clamp(gray_haze_ratio)

    score = 100.0 * (
        0.25 * low_contrast_risk
        + 0.20 * low_edge_risk
        + 0.15 * blur_risk
        + 0.40 * haze_risk
    )
    return clamp(score / 100.0) * 100.0


def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))
