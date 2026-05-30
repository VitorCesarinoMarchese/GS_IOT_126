"""Entry point for webcam or video processing.

Run from the vision directory:
    python -m src.main
"""

from __future__ import annotations

from src.config import AppConfig
from src.detector import VisionDetector


def main() -> None:
    config = AppConfig.from_env()
    if not config.roboflow.is_complete():
        print(f"[LunarDust Detector] {config.roboflow.missing_message()}")
        if not config.allow_opencv_fallback:
            raise SystemExit("Roboflow configuration is required when ALLOW_OPENCV_FALLBACK=false")

    detector = VisionDetector(config)
    try:
        detector.run()
    except KeyboardInterrupt:
        print("\n[LunarDust Detector] mission scan stopped by operator")


if __name__ == "__main__":
    main()
