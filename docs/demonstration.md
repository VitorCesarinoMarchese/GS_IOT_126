# Demonstration Guide

## Goal

Show LunarDust Detector as a simple mission control prototype for environmental visibility monitoring.

## Suggested script

1. Start the backend.
2. Start the React dashboard.
3. Configure Roboflow credentials.
4. Run the vision module with webcam or a video file.
5. Show the latest visibility status and dust risk level updating.
6. Explain the Roboflow class and OpenCV metrics.
7. Trigger or simulate low visibility, smoke/dust, blur, or low light.
8. Show high risk alert and snapshot path when available.
9. Use the date period filter.
10. Show historical charts, risk summary, status summary, and detection table.

## Screenshot placeholders

- `docs/screenshots/dashboard-overview.png` — Mission Control Dashboard.
- `docs/screenshots/latest-detection.png` — Latest Detection cards.
- `docs/screenshots/charts.png` — Dust, brightness, contrast, and confidence history.
- `docs/screenshots/high-risk-snapshot.png` — Critical visibility snapshot.

## Video demonstration placeholder

Add final video link here:

```txt
https://example.com/lunardust-detector-demo
```

## Academic talking points

- Roboflow provides the AI classification.
- OpenCV metrics make decisions explainable.
- Go backend validates and persists detection events.
- SQLite enables historical queries without extra infrastructure.
- React dashboard summarizes mission safety status clearly.
