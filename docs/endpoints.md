# Endpoints REST

URL base: `http://localhost:8080`

## POST `/api/vision/detections`

Registra um evento de detecção visual de fogo/fumaça.

```json
{
  "deviceId": "lunar-fire-camera-01",
  "hazardStatus": "Smoke and Fire",
  "riskLevel": "high",
  "confidence": 0.94,
  "brightness": 82.5,
  "contrast": 33.2,
  "blurScore": 150.4,
  "smokeScore": 68.5,
  "fireScore": 91.2,
  "redOrangeRatio": 0.28,
  "edgeDensity": 0.11,
  "frameSource": "webcam",
  "modelProvider": "roboflow",
  "capturedAt": "2026-05-30T15:30:00Z",
  "imagePath": "snapshots/high-risk-fire-smoke-2026-05-30-153000.jpg"
}
```

Valores permitidos para `hazardStatus`: `Fire`, `Smoke`, `None`, `Smoke and Fire`.
Valores permitidos para `riskLevel`: `low`, `medium`, `high`.

## GET `/api/vision/detections/latest`

Retorna a detecção mais recente. Se ainda não houver registros, retorna `200 OK` com `data: null` para permitir estado vazio no frontend sem erro 404.

## GET `/api/vision/detections?from=YYYY-MM-DD&to=YYYY-MM-DD`

Retorna detecções filtradas por período. A data `to` é inclusiva.

## GET `/api/vision/risk-summary?from=YYYY-MM-DD&to=YYYY-MM-DD`

Retorna a contagem de detecções agrupada por nível de risco.

## GET `/api/vision/status-summary?from=YYYY-MM-DD&to=YYYY-MM-DD`

Retorna a contagem de detecções agrupada por classe de perigo.

## GET `/api/vision/metrics-summary?from=YYYY-MM-DD&to=YYYY-MM-DD`

Retorna médias de brilho, contraste, blur score, smoke score, fire score, red/orange ratio, edge density e a quantidade de registros.

## Formato de erro

```json
{
  "error": "detection validation failed",
  "details": {
    "hazardStatus": "hazardStatus must be Fire, Smoke, None, or Smoke and Fire"
  }
}
```
