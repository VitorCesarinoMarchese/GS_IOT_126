# Guia de Demonstração

## Objetivo

Apresentar o LunarDust Detector como um protótipo simples de central de missão para monitoramento de visibilidade ambiental.

## Roteiro sugerido

1. Iniciar o backend.
2. Iniciar o dashboard React.
3. Configurar as credenciais do Roboflow.
4. Executar o módulo de visão com webcam ou arquivo de vídeo.
5. Mostrar a atualização do status de visibilidade e do nível de risco de poeira.
6. Explicar a classe retornada pelo Roboflow e as métricas do OpenCV.
7. Simular ou provocar baixa visibilidade, fumaça/poeira, desfoque ou pouca luz.
8. Mostrar o alerta de alto risco e o caminho do snapshot, quando disponível.
9. Usar o filtro por período.
10. Mostrar gráficos históricos, resumo de risco, resumo de status e tabela de detecções.

## Placeholders de screenshots

- `docs/screenshots/dashboard-overview.png` — visão geral do Mission Control Dashboard.
- `docs/screenshots/latest-detection.png` — cards da última detecção.
- `docs/screenshots/charts.png` — histórico de dust score, brilho, contraste e confiança.
- `docs/screenshots/high-risk-snapshot.png` — snapshot de visibilidade crítica.

## Placeholder de vídeo de demonstração

Adicionar o link final do vídeo aqui:

```txt
https://example.com/lunardust-detector-demo
```

## Pontos para apresentação acadêmica

- O Roboflow fornece a classificação por IA.
- As métricas do OpenCV tornam a decisão explicável.
- O backend em Go valida e persiste os eventos de detecção.
- O SQLite permite consultas históricas sem infraestrutura complexa.
- O dashboard React resume claramente o status de segurança da missão.
