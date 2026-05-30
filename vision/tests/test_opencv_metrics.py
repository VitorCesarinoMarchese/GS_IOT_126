import unittest

import numpy as np

from src.opencv_metrics import calculate_metrics


class OpenCVMetricsTest(unittest.TestCase):
    def test_constant_frame_has_expected_brightness_and_low_detail(self):
        frame = np.full((24, 24, 3), 50, dtype=np.uint8)

        metrics = calculate_metrics(frame)

        self.assertAlmostEqual(metrics.brightness, 50.0, places=1)
        self.assertAlmostEqual(metrics.contrast, 0.0, places=1)
        self.assertAlmostEqual(metrics.blur_score, 0.0, places=1)
        self.assertAlmostEqual(metrics.edge_density, 0.0, places=3)
        self.assertGreater(metrics.dust_score, 60.0)

    def test_high_contrast_frame_reports_higher_contrast(self):
        frame = np.zeros((20, 20, 3), dtype=np.uint8)
        frame[:, 10:] = 255

        metrics = calculate_metrics(frame)

        self.assertAlmostEqual(metrics.brightness, 127.5, places=1)
        self.assertGreater(metrics.contrast, 100.0)
        self.assertLess(metrics.dust_score, 60.0)

    def test_frame_with_edges_reports_edge_density(self):
        frame = np.zeros((64, 64, 3), dtype=np.uint8)
        frame[16:48, 16:48] = 255

        metrics = calculate_metrics(frame)

        self.assertGreater(metrics.edge_density, 0.0)
        self.assertGreater(metrics.blur_score, 0.0)


if __name__ == "__main__":
    unittest.main()
