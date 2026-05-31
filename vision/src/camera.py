"""Frame capture from webcam or video file."""

from __future__ import annotations

import cv2


class FrameCapture:
    def __init__(self, source: str | int = 0):
        self.source = source
        if isinstance(source, int):
            self._capture = cv2.VideoCapture(source, cv2.CAP_V4L2)
        else:
            self._capture = cv2.VideoCapture(source)
        if not self._capture.isOpened():
            raise RuntimeError(f"could not open frame source: {source}")

    def read(self):
        ok, frame = self._capture.read()
        if not ok:
            return None
        return frame

    def release(self) -> None:
        self._capture.release()

    def __enter__(self) -> "FrameCapture":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.release()
