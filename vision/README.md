# Módulo de Visão do LunarFire Watch

Captura frames de webcam ou vídeo, envia as imagens ao Roboflow para classificação de fogo/fumaça, calcula métricas explicáveis com OpenCV e publica eventos de detecção no backend em Go.

## Variáveis de ambiente

Obrigatórias para usar o Roboflow como classificador principal:

```sh
export ROBOFLOW_API_KEY="sua-chave"
export ROBOFLOW_MODEL_ID="seu-modelo"
export ROBOFLOW_MODEL_VERSION="1"
export ROBOFLOW_INFERENCE_URL="https://detect.roboflow.com"
```

Configurações opcionais de execução:

```sh
export BACKEND_URL="http://localhost:8080"
export DEVICE_ID="lunar-fire-camera-01"
export VISION_SOURCE="0"              # índice da webcam ou caminho do vídeo
export FRAME_SOURCE="webcam"
export SEND_INTERVAL_SECONDS="3"
export SAVE_HIGH_RISK_SNAPSHOTS="true"
export ALLOW_OPENCV_FALLBACK="true"
```

Se variáveis do Roboflow estiverem ausentes, o módulo mostra os nomes faltantes e usa fallback com OpenCV quando `ALLOW_OPENCV_FALLBACK=true`.

## Checagem anti falso positivo de fogo

Quando o Roboflow retorna `Fire` ou `Smoke and Fire`, o módulo exige evidência visual mínima de chama pelo OpenCV (`fireScore >= 10`). Sem essa evidência, `Fire` vira `None` e `Smoke and Fire` vira `Smoke` ou `None`, reduzindo casos em que mão, rosto ou objeto desfocado aparecem como fogo.

## Executar

```sh
cd vision
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m src.main
```

Pressione `q` ou `Ctrl+C` para parar o scan.

## Testes

```sh
cd vision
python -m unittest discover -s tests
```
