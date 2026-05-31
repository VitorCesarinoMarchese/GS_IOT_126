import unittest

import numpy as np

from src.opencv_metrics import calculate_metrics


class OpenCVMetricsTest(unittest.TestCase):
    def test_gray_hazy_frame_has_high_smoke_score_and_low_fire_score(self):
        frame = np.full((24, 24, 3), 130, dtype=np.uint8)

        metrics = calculate_metrics(frame)

        self.assertAlmostEqual(metrics.brightness, 130.0, places=1)
        self.assertAlmostEqual(metrics.contrast, 0.0, places=1)
        self.assertAlmostEqual(metrics.blur_score, 0.0, places=1)
        self.assertAlmostEqual(metrics.edge_density, 0.0, places=3)
        self.assertGreater(metrics.smoke_score, 60.0)
        self.assertLess(metrics.fire_score, 5.0)

    def test_red_orange_frame_has_high_fire_score(self):
        frame = np.zeros((32, 32, 3), dtype=np.uint8)
        frame[:, :] = (0, 90, 255)  # BGR orange/red fire-like color

        metrics = calculate_metrics(frame)

        self.assertGreater(metrics.red_orange_ratio, 0.95)
        self.assertGreater(metrics.fire_score, 80.0)
        self.assertLess(metrics.smoke_score, 70.0)

    def test_frame_with_edges_reports_edge_density(self):
        frame = np.zeros((64, 64, 3), dtype=np.uint8)
        frame[16:48, 16:48] = 255

        metrics = calculate_metrics(frame)

        self.assertGreater(metrics.edge_density, 0.0)
        self.assertGreater(metrics.blur_score, 0.0)


if __name__ == "__main__":
    unittest.main()
