import unittest
from unittest.mock import patch

import cv2

from src.camera import FrameCapture


class FrameCaptureTest(unittest.TestCase):
    def test_integer_webcam_source_uses_v4l2_backend(self):
        with patch("src.camera.cv2.VideoCapture") as video_capture:
            video_capture.return_value.isOpened.return_value = True

            capture = FrameCapture(0)
            capture.release()

        video_capture.assert_called_once_with(0, cv2.CAP_V4L2)

    def test_file_source_uses_default_backend(self):
        with patch("src.camera.cv2.VideoCapture") as video_capture:
            video_capture.return_value.isOpened.return_value = True

            capture = FrameCapture("demo.mp4")
            capture.release()

        video_capture.assert_called_once_with("demo.mp4")


if __name__ == "__main__":
    unittest.main()
