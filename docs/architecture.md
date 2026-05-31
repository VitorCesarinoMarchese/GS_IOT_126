# Arquitetura do LunarFire Watch

## Problema

Ambientes isolados e extremos podem ter risco elevado quando sinais visuais de fogo ou fumaça não são identificados rapidamente. O LunarFire Watch simula um sistema visual de segurança para bases lunares, habitats em Marte, laboratórios, áreas industriais, mineração, construção civil e abrigos remotos.

## Solução proposta

O protótipo captura frames, lê scores brutos do Roboflow para `Fire`, `Smoke`, `None` e `Smoke and Fire`, aplica suavização temporal e confirmação de estabilidade, calcula métricas explicáveis com OpenCV, armazena eventos em SQLite por meio de uma API REST em Go e visualiza a telemetria em um dashboard React com identidade de central de missão.

## Tecnologias

- Visão Computacional: Python, OpenCV, NumPy, Roboflow hosted inference, HTTP REST
- Backend: Go, Gin, SQLite, migrations com Goose
- Frontend: React, TypeScript, Tailwind CSS, componentes no estilo shadcn/ui, Recharts

## Fluxo de dados

```txt
Webcam/vídeo
  -> módulo de visão em Python
  -> scores Roboflow + decisão temporal + métricas OpenCV
  -> POST /api/vision/detections
  -> validação no backend Go
  -> tabela SQLite hazard_detections
  -> Dashboard Mission Control Fire Safety em React
```

## Componentes principais

- `vision/src/main.py`: inicia o scan de segurança por visão computacional.
- `vision/src/roboflow_client.py`: envia frames codificados para o Roboflow e extrai confidências de fumaça/fogo.
- `vision/src/decision.py`: aplica limiares, suavização temporal e confirmação de estabilidade para evitar falso positivo em webcam comum.
- `vision/src/opencv_metrics.py`: calcula brilho, contraste, desfoque, smoke score, fire score, red/orange ratio e densidade de bordas.
- `backend/internal/handlers`: endpoints REST.
- `backend/internal/services`: persistência SQLite e resumos.
- `frontend/src/pages/Dashboard.tsx`: dashboard Orbital Radar principal e alternativas acessíveis diretamente por rota, com gráficos, resumos, filtro por período e preview de snapshot.
- `frontend/src/App.tsx`: define a rota principal `/` como Orbital Radar e mantém rotas alternativas sem exibir seletor visual no dashboard.
