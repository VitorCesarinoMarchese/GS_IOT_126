# LunarDust Detector Vision Module

Captures webcam or video frames, sends them to Roboflow for visibility classification, calculates explainable OpenCV metrics, and posts detection events to the Go backend.

## Environment

Required for Roboflow primary classification:

```sh
export ROBOFLOW_API_KEY="your-key"
export ROBOFLOW_MODEL_ID="your-model"
export ROBOFLOW_MODEL_VERSION="1"
export ROBOFLOW_INFERENCE_URL="https://detect.roboflow.com"
```

Optional runtime settings:

```sh
export BACKEND_URL="http://localhost:8080"
export DEVICE_ID="lunar-dust-camera-01"
export VISION_SOURCE="0"              # webcam index or video path
export FRAME_SOURCE="webcam"
export SEND_INTERVAL_SECONDS="3"
export SAVE_HIGH_RISK_SNAPSHOTS="true"
export ALLOW_OPENCV_FALLBACK="true"
```

If Roboflow variables are missing, the module prints the missing names and uses OpenCV fallback when `ALLOW_OPENCV_FALLBACK=true`.

## Run

```sh
cd vision
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m src.main
```

Press `q` or `Ctrl+C` to stop the scan.

## Tests

```sh
cd vision
python -m unittest discover -s tests
```
