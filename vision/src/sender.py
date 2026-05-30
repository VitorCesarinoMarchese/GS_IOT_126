"""HTTP sender for backend detection events."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests


@dataclass
class DetectionSender:
    backend_url: str
    timeout_seconds: float = 5.0

    def send(self, payload: dict[str, Any]) -> dict[str, Any]:
        url = self.backend_url.rstrip("/") + "/api/vision/detections"
        response = requests.post(url, json=payload, timeout=self.timeout_seconds)
        response.raise_for_status()
        if response.content:
            return response.json()
        return {}
