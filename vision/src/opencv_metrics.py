"""Explainable OpenCV metrics for LunarDust Detector.

The formulas are intentionally simple for academic presentation:
- brightness: average grayscale intensity (0 dark, 255 bright)
- contrast: standard deviation of grayscale values
- blur_score: variance of the Laplacian response
- edge_density: percentage of Canny edge pixels
- dust_score: 0-100 weighted risk estimate from low contrast, low edge density,
  abnormal brightness, and blur. High brightness + low contrast can indicate haze;
  low brightness can indicate low light; low edge density can indicate dust/smoke.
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
    dust_score: float
    edge_density: float


def calculate_metrics(frame: np.ndarray) -> VisionMetrics:
    """Calculate explainable visibility metrics for a BGR or grayscale frame."""
    gray = to_gray(frame)

    brightness = float(np.mean(gray))
    contrast = float(np.std(gray))
    blur_score = float(cv2.Laplacian(gray, cv2.CV_64F).var())

    edges = cv2.Canny(gray, 50, 150)
    edge_density = float(np.count_nonzero(edges) / edges.size)

    dust_score = calculate_dust_score(
        brightness=brightness,
        contrast=contrast,
        blur_score=blur_score,
        edge_density=edge_density,
    )

    return VisionMetrics(
        brightness=round(brightness, 2),
        contrast=round(contrast, 2),
        blur_score=round(blur_score, 2),
        dust_score=round(dust_score, 2),
        edge_density=round(edge_density, 4),
    )


def to_gray(frame: np.ndarray) -> np.ndarray:
    if frame is None or frame.size == 0:
        raise ValueError("frame must be a non-empty image")
    if len(frame.shape) == 2:
        return frame
    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


def calculate_dust_score(
    *,
    brightness: float,
    contrast: float,
    blur_score: float,
    edge_density: float,
) -> float:
    """Estimate dust/haze/smoke risk from simple visual degradation signals.

    The score is not a replacement for Roboflow. It explains why a frame may have
    poor visibility and helps with the project presentation.
    """
    low_contrast_risk = clamp((60.0 - contrast) / 60.0)
    low_edge_risk = clamp((0.12 - edge_density) / 0.12)
    blur_risk = clamp((120.0 - blur_score) / 120.0)

    if brightness < 45.0:
        brightness_risk = clamp((45.0 - brightness) / 45.0)
    elif brightness > 210.0:
        brightness_risk = clamp((brightness - 210.0) / 45.0)
    else:
        brightness_risk = 0.0

    score = 100.0 * (
        0.35 * low_contrast_risk
        + 0.25 * low_edge_risk
        + 0.20 * blur_risk
        + 0.20 * brightness_risk
    )
    return clamp(score / 100.0) * 100.0


def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))
