# Computer Vision Flow

## Capture

`vision/src/camera.py` opens a webcam index or video path using OpenCV `VideoCapture`.

## Processing per relevant frame

1. Capture frame.
2. Calculate OpenCV metrics.
3. Send frame to Roboflow for primary classification.
4. Combine Roboflow class and OpenCV metrics.
5. Build backend payload.
6. Send one detection every configured interval, or immediately for high risk.
7. Save a snapshot for high risk when enabled.

## OpenCV metrics

- Brightness: average grayscale pixel intensity.
- Contrast: standard deviation of grayscale values.
- Blur score: Laplacian variance.
- Edge density: percentage of Canny edge pixels.
- Dust score: weighted 0-100 score from low contrast, reduced edge density, abnormal brightness, and blur.

Interpretation:

- High brightness with low contrast may indicate haze.
- Low brightness may indicate low light.
- Low edge density may indicate dust, smoke, or poor visibility.
- Very low contrast may indicate critical visibility.

## Risk model

High risk takes priority.

- `low`: clear status, acceptable confidence, low dust score, normal brightness/contrast.
- `medium`: low light, dusty/smoky status, moderate dust score, low brightness, or low contrast.
- `high`: critical visibility, high dust score, extremely low brightness, or extremely low contrast.

## Fallback

Roboflow remains the intended primary classifier. If credentials or the service are unavailable and `ALLOW_OPENCV_FALLBACK=true`, the module temporarily classifies using OpenCV heuristics and marks `modelProvider` as `opencv-fallback`.
