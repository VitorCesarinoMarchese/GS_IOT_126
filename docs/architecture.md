# Arquitetura do LunarDust Detector

## Problema

Ambientes isolados e extremos podem perder visibilidade por causa de poeira, fumaça, névoa, pouca luz ou desfoque da câmera. O LunarDust Detector simula um sistema de monitoramento visual para bases lunares, habitats em Marte, áreas de mineração, canteiros de obra, laboratórios, espaços industriais e abrigos remotos.

## Solução proposta

O protótipo captura frames, classifica a visibilidade com Roboflow, calcula métricas explicáveis com OpenCV, armazena eventos de detecção em SQLite por meio de uma API REST em Go e visualiza a telemetria em um dashboard React com identidade de central de missão.

## Tecnologias

- Visão Computacional: Python, OpenCV, NumPy, Roboflow hosted inference, HTTP REST
- Backend: Go, Gin, SQLite, migrations com Goose
- Frontend: React, TypeScript, Tailwind CSS, componentes no estilo shadcn/ui, Recharts

## Fluxo de dados

```txt
Webcam/vídeo
  -> módulo de visão em Python
  -> classificação Roboflow + métricas OpenCV
  -> POST /api/vision/detections
  -> validação no backend Go
  -> tabela SQLite vision_detections
  -> Dashboard Mission Control em React
```

## Componentes principais

- `vision/src/main.py`: inicia o scan ambiental por visão computacional.
- `vision/src/roboflow_client.py`: envia frames codificados para o Roboflow.
- `vision/src/opencv_metrics.py`: calcula brilho, contraste, desfoque, dust score e densidade de bordas.
- `backend/internal/handlers`: endpoints REST.
- `backend/internal/services`: persistência SQLite e resumos.
- `frontend/src/pages/Dashboard.tsx`: dashboard com gráficos, resumos, filtro por período e preview de snapshot.
