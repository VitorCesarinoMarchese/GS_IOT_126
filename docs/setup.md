# Configuração e execução

## Requisitos

- Go 1.22+
- Python 3.11+
- Node.js 20+
- Webcam ou arquivo de vídeo
- Credenciais do Roboflow para classificação de imagem

## Backend

```sh
cd backend
go test ./...
go run ./cmd/api
```

Variáveis opcionais:

```sh
export PORT=8080
export LUNARFIRE_DB_PATH=lunar_fire.db
export MIGRATIONS_DIR=./migrations
export SNAPSHOTS_DIR=../vision/snapshots
```

As migrations do Goose rodam automaticamente ao iniciar o servidor.

## Módulo de visão computacional

```sh
cd vision
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests
python -m src.main
```

Configuração:

```sh
export BACKEND_URL=http://localhost:8080
export DEVICE_ID=lunar-fire-camera-01
export VISION_SOURCE=0                 # índice da webcam ou caminho do vídeo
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

Variável opcional:

```sh
export VITE_API_BASE_URL=http://localhost:8080
```

Abra a URL do Vite no navegador e use o filtro por período para atualizar gráficos e resumos.

O layout escolhido como principal é o **Orbital Radar**. A rota `/` abre esse layout por padrão.

Rotas de layout ainda disponíveis para comparação:

```txt
/designs/mission-control
/designs/habitat-ops
/designs/orbital-radar
/designs/emergency-wall
```

A cor primária do frontend é vermelho, alinhada ao tema de alerta de fogo/fumaça. O Orbital Radar possui skeleton loading animado enquanto a telemetria é carregada.

## Rodar todas as verificações locais

```sh
(cd backend && go test ./...)
(cd vision && python -m unittest discover -s tests)
(cd frontend && npm test && npm run build)
```
