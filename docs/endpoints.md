# REST Endpoints

Base URL: `http://localhost:8080`

## POST `/api/vision/detections`

Registers one vision detection event.

```json
{
  "deviceId": "lunar-dust-camera-01",
  "visibilityStatus": "dusty_or_smoky",
  "riskLevel": "medium",
  "confidence": 0.91,
  "brightness": 42.5,
  "contrast": 18.7,
  "blurScore": 120.3,
  "dustScore": 71.2,
  "edgeDensity": 0.14,
  "frameSource": "webcam",
  "modelProvider": "roboflow",
  "capturedAt": "2026-05-30T15:30:00Z",
  "imagePath": "snapshots/high-risk-2026-05-30-153000.jpg"
}
```

Allowed `visibilityStatus`: `clear`, `low_light`, `dusty_or_smoky`, `critical_visibility`.
Allowed `riskLevel`: `low`, `medium`, `high`.

## GET `/api/vision/detections/latest`

Returns the latest detection.

## GET `/api/vision/detections?from=YYYY-MM-DD&to=YYYY-MM-DD`

Returns detections filtered by period. `to` is inclusive for the selected date.

## GET `/api/vision/risk-summary?from=YYYY-MM-DD&to=YYYY-MM-DD`

Returns counts grouped by risk level.

## GET `/api/vision/status-summary?from=YYYY-MM-DD&to=YYYY-MM-DD`

Returns counts grouped by visibility status.

## GET `/api/vision/metrics-summary?from=YYYY-MM-DD&to=YYYY-MM-DD`

Returns average brightness, contrast, blur score, dust score, edge density, and count.

## Error format

```json
{
  "error": "detection validation failed",
  "details": {
    "visibilityStatus": "visibilityStatus must be clear, low_light, dusty_or_smoky, or critical_visibility"
  }
}
```
