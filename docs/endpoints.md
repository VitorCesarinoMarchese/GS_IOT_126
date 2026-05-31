# Endpoints REST

URL base: `http://localhost:8080`

## POST `/api/vision/detections`

Registra um evento de detecção visual.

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

Valores permitidos para `visibilityStatus`: `clear`, `low_light`, `dusty_or_smoky`, `critical_visibility`.
Valores permitidos para `riskLevel`: `low`, `medium`, `high`.

## GET `/api/vision/detections/latest`

Retorna a detecção mais recente.

## GET `/api/vision/detections?from=YYYY-MM-DD&to=YYYY-MM-DD`

Retorna detecções filtradas por período. A data `to` é inclusiva.

## GET `/api/vision/risk-summary?from=YYYY-MM-DD&to=YYYY-MM-DD`

Retorna a contagem de detecções agrupada por nível de risco.

## GET `/api/vision/status-summary?from=YYYY-MM-DD&to=YYYY-MM-DD`

Retorna a contagem de detecções agrupada por status de visibilidade.

## GET `/api/vision/metrics-summary?from=YYYY-MM-DD&to=YYYY-MM-DD`

Retorna médias de brilho, contraste, blur score, dust score, edge density e a quantidade de registros.

## Formato de erro

```json
{
  "error": "detection validation failed",
  "details": {
    "visibilityStatus": "visibilityStatus must be clear, low_light, dusty_or_smoky, or critical_visibility"
  }
}
```
