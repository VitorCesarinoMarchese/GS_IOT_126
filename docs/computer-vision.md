# Fluxo de Visão Computacional

## Captura

`vision/src/camera.py` abre uma webcam ou um arquivo de vídeo usando `VideoCapture` do OpenCV.

## Processamento por frame relevante

1. Captura o frame.
2. Calcula métricas explicáveis com OpenCV.
3. Envia o frame ao Roboflow para classificação principal.
4. Extrai scores brutos de fumaça e fogo do Roboflow.
5. Aplica suavização temporal e limiares mais rígidos em `vision/src/decision.py`.
6. Confirma alertas altos apenas quando a classificação fica estável por múltiplos frames.
7. Monta o payload para o backend.
8. Envia uma detecção a cada intervalo configurado, ou imediatamente em caso de alto risco confirmado.
9. Salva um snapshot quando o risco alto confirmado é enviado e a opção está habilitada.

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

## Camada de decisão segura

O Roboflow continua sendo a fonte principal de IA, mas a classe retornada não vira alerta diretamente. O módulo lê scores brutos de fumaça e fogo, trata esses valores como sinais e aplica limiares mais conservadores:

- Se `max(smoke, fire) < 60`: `None` / `low`.
- Se `fire >= 80` ou `smoke >= 85`: `Smoke and Fire` / `critical` internamente.
- Se `fire >= 65` e `smoke >= 70`: `Smoke and Fire` / `high`.
- Se `fire >= 65`: `Fire` / `high`.
- Se `smoke >= 70`: `Smoke` / `medium`.
- Caso contrário: `None` / `low`.

Como o contrato REST atual aceita apenas `low`, `medium` e `high`, o risco interno `critical` é enviado ao backend como `high`.

## Suavização temporal e estabilidade

`vision/src/decision.py` mantém uma janela móvel de 10 frames para suavizar os scores brutos de fumaça e fogo. A classificação usa os valores suavizados, reduzindo picos isolados.

Alertas `high` ou `critical` só são liberados quando a mesma classificação arriscada aparece pelo menos 3 vezes nos últimos 5 frames processados. Antes disso, o resultado final enviado permanece `None` / `low`.

Exemplo de log de depuração:

```txt
[LunarFire Watch] raw smoke=44.91 fire=12.59 smooth_smoke=43.80 smooth_fire=14.20 classified=None low sent=None low
```

## Modelo de risco

O risco alto confirmado tem prioridade sobre os demais.

- `None`: risco `low`.
- `Smoke`: risco `medium`.
- `Fire`: risco `high` após estabilidade.
- `Smoke and Fire`: risco `high` após estabilidade.

## Fallback

O Roboflow continua sendo o classificador principal pretendido. Se as credenciais ou o serviço estiverem indisponíveis e `ALLOW_OPENCV_FALLBACK=true`, o módulo classifica temporariamente usando heurísticas do OpenCV e marca `modelProvider` como `opencv-fallback`.
