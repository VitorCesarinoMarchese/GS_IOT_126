# Fluxo de Visão Computacional

## Captura

`vision/src/camera.py` abre uma webcam ou um arquivo de vídeo usando `VideoCapture` do OpenCV.

## Processamento por frame relevante

1. Captura o frame.
2. Calcula métricas explicáveis com OpenCV.
3. Envia o frame ao Roboflow para classificação principal.
4. Combina a classe do Roboflow com as métricas do OpenCV.
5. Monta o payload para o backend.
6. Envia uma detecção a cada intervalo configurado, ou imediatamente em caso de alto risco.
7. Salva um snapshot quando o risco é alto e a opção está habilitada.

## Classes de classificação

O modelo Roboflow deve ser de **classificação de imagem** com as classes:

- `Fire`
- `Smoke`
- `None`
- `Smoke and Fire`

## Métricas do OpenCV

- Brilho: média da intensidade dos pixels em escala de cinza.
- Contraste: desvio padrão dos valores em escala de cinza.
- Blur score: variância do Laplaciano.
- Edge density: porcentagem de pixels detectados como borda pelo Canny.
- Red/orange ratio: proporção de pixels vermelho/laranja no espaço HSV.
- Fire score: pontuação de 0 a 100 baseada em cores vermelho/laranja e brilho.
- Smoke score: pontuação de 0 a 100 baseada em baixo contraste, baixa densidade de bordas, pixels acinzentados e desfoque.

Interpretação:

- Alto red/orange ratio pode indicar chamas.
- Alto fire score indica maior probabilidade visual de fogo.
- Baixo contraste, poucas bordas e muitos pixels acinzentados podem indicar fumaça.
- Alto smoke score indica maior probabilidade visual de fumaça ou névoa densa.

## Sanity check OpenCV + Roboflow

O Roboflow continua sendo o classificador principal, mas o módulo aplica uma checagem simples para evitar falso positivo de fogo em webcam comum:

- Se o Roboflow retornar `Fire` e o `fireScore` do OpenCV for menor que `10`, a classe enviada vira `None`.
- Se o Roboflow retornar `Smoke and Fire` e o `fireScore` for menor que `10`, a parte de fogo é removida: vira `Smoke` quando `smokeScore >= 45`, ou `None` quando não há evidência visual suficiente.

Essa regra evita marcar uma pessoa, mão ou objeto desfocado como fogo quando não há pixels vermelho/laranja compatíveis com chama.

## Modelo de risco

O risco alto tem prioridade sobre os demais.

- `None`: risco `low`, salvo se métricas indicarem perigo visual claro.
- `Smoke`: risco `medium`.
- `Fire`: risco `high`.
- `Smoke and Fire`: risco `high`.

## Fallback

O Roboflow continua sendo o classificador principal pretendido. Se as credenciais ou o serviço estiverem indisponíveis e `ALLOW_OPENCV_FALLBACK=true`, o módulo classifica temporariamente usando heurísticas do OpenCV e marca `modelProvider` como `opencv-fallback`.
