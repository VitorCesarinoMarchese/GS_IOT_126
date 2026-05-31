# Fluxo de Visão Computacional

## Captura

`vision/src/camera.py` abre uma webcam ou um arquivo de vídeo usando `VideoCapture` do OpenCV.

## Processamento por frame relevante

1. Captura o frame.
2. Calcula métricas com OpenCV.
3. Envia o frame ao Roboflow para classificação principal.
4. Combina a classe do Roboflow com as métricas do OpenCV.
5. Monta o payload para o backend.
6. Envia uma detecção a cada intervalo configurado, ou imediatamente em caso de alto risco.
7. Salva um snapshot quando o risco é alto e a opção está habilitada.

## Métricas do OpenCV

- Brilho: média da intensidade dos pixels em escala de cinza.
- Contraste: desvio padrão dos valores em escala de cinza.
- Blur score: variância do Laplaciano.
- Edge density: porcentagem de pixels detectados como borda pelo Canny.
- Dust score: pontuação de 0 a 100 calculada a partir de baixo contraste, baixa densidade de bordas, brilho anormal e desfoque.

Interpretação:

- Brilho alto com baixo contraste pode indicar névoa ou poeira suspensa.
- Brilho baixo pode indicar baixa luminosidade.
- Baixa densidade de bordas pode indicar poeira, fumaça ou baixa visibilidade.
- Contraste muito baixo pode indicar visibilidade crítica.

## Modelo de risco

O risco alto tem prioridade sobre os demais.

- `low`: status claro, confiança aceitável, baixo dust score e brilho/contraste normais.
- `medium`: baixa luz, status dusty/smoky, dust score moderado, baixo brilho ou baixo contraste.
- `high`: visibilidade crítica, dust score alto, brilho extremamente baixo ou contraste extremamente baixo.

## Fallback

O Roboflow continua sendo o classificador principal pretendido. Se as credenciais ou o serviço estiverem indisponíveis e `ALLOW_OPENCV_FALLBACK=true`, o módulo classifica temporariamente usando heurísticas do OpenCV e marca `modelProvider` como `opencv-fallback`.
