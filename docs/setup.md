# Setup

## Requirements

- Go 1.22+
- Python 3.11+
- Node.js 20+
- Webcam or video file
- Roboflow API credentials for primary AI classification

## Backend

```sh
cd backend
go test ./...
go run ./cmd/api
```

Optional environment:

```sh
export PORT=8080
export LUNARDUST_DB_PATH=lunar_dust.db
export MIGRATIONS_DIR=./migrations
export SNAPSHOTS_DIR=../vision/snapshots
```

Goose migrations run automatically at startup.

## Vision module

```sh
cd vision
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests
python -m src.main
```

Configuration:

```sh
export BACKEND_URL=http://localhost:8080
export DEVICE_ID=lunar-dust-camera-01
export VISION_SOURCE=0                 # webcam index or video path
export FRAME_SOURCE=webcam
export SEND_INTERVAL_SECONDS=3
export SAVE_HIGH_RISK_SNAPSHOTS=true
export ALLOW_OPENCV_FALLBACK=true
```

## Frontend

```sh
cd frontend
npm install
npm test
npm run dev
```

Optional environment:

```sh
export VITE_API_BASE_URL=http://localhost:8080
```

Open the Vite URL and use the period filter to update charts and summaries.

## Run all local checks

```sh
(cd backend && go test ./...)
(cd vision && python -m unittest discover -s tests)
(cd frontend && npm test && npm run build)
```
