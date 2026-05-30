# LunarDust Detector Architecture

## Problem

Isolated and extreme environments can lose visibility because of dust, smoke, haze, low light, or camera blur. LunarDust Detector simulates a visual monitoring system for lunar bases, Mars habitats, mining areas, construction sites, laboratories, industrial spaces, and remote shelters.

## Proposed solution

The prototype captures frames, classifies visibility with Roboflow, calculates explainable OpenCV metrics, stores detection events in SQLite through a Go REST API, and visualizes mission telemetry in a React dashboard.

## Stack

- Computer Vision: Python, OpenCV, NumPy, Roboflow hosted inference, HTTP REST
- Backend: Go, Gin, SQLite, Goose migrations
- Frontend: React, TypeScript, Tailwind CSS, shadcn-style components, Recharts

## Data flow

```txt
Webcam/video
  -> Python vision module
  -> Roboflow classification + OpenCV metrics
  -> POST /api/vision/detections
  -> Go backend validation
  -> SQLite vision_detections table
  -> React Mission Control Dashboard
```

## Main components

- `vision/src/main.py`: starts the environmental vision scan.
- `vision/src/roboflow_client.py`: sends encoded frames to Roboflow.
- `vision/src/opencv_metrics.py`: calculates brightness, contrast, blur, dust score, and edge density.
- `backend/internal/handlers`: REST endpoints.
- `backend/internal/services`: SQLite persistence and summaries.
- `frontend/src/pages/Dashboard.tsx`: mission control dashboard with charts, summaries, period filter, and snapshot preview.
