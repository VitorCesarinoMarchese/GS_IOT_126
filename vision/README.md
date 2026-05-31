# Módulo de Visão do LunarFire Watch

Captura frames de webcam ou vídeo, envia as imagens ao Roboflow para classificação de fogo/fumaça, calcula métricas explicáveis com OpenCV e publica eventos de detecção no backend em Go.

## Variáveis de ambiente

Obrigatórias para usar o Roboflow como classificador principal:

```sh
export ROBOFLOW_API_KEY="sua-chave"
export ROBOFLOW_MODEL_ID="seu-modelo"
export ROBOFLOW_MODEL_VERSION="1"
export ROBOFLOW_INFERENCE_URL="https://classify.roboflow.com"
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

## Decisão segura contra falso positivo

O Roboflow fornece scores brutos de fumaça e fogo, mas esses valores não viram alerta diretamente. `vision/src/decision.py` aplica limiares rígidos, suavização temporal de 10 frames e só libera alerta `high`/`critical` quando a mesma classificação arriscada aparece pelo menos 3 vezes nos últimos 5 frames.

Scores de sala normal, por exemplo `smoke=45` e `fire=15`, permanecem `None` / `low`. O risco interno `critical` é convertido para `high` no payload porque o contrato atual do backend aceita apenas `low`, `medium` e `high`.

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
