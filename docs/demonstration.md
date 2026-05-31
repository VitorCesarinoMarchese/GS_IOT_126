# Guia de Demonstração

## Objetivo

Apresentar o LunarFire Watch como um protótipo simples de central de missão para detecção visual de fogo e fumaça.

## Roteiro sugerido

1. Iniciar o backend.
2. Iniciar o dashboard React e abrir `/`, que usa o layout Orbital Radar por padrão.
3. Configurar as credenciais do Roboflow.
4. Executar o módulo de visão com webcam ou arquivo de vídeo.
5. Mostrar a atualização da classe de perigo (`Fire`, `Smoke`, `None`, `Smoke and Fire`) e do nível de risco.
6. Explicar que o Roboflow fornece scores brutos, enquanto `vision/src/decision.py` aplica suavização temporal e estabilidade antes do alerta.
7. Mostrar no terminal o log com `raw smoke`, `raw fire`, `smooth_smoke`, `smooth_fire`, classificação interna e resultado enviado.
8. Simular ou demonstrar cenas com fumaça, fogo, ambos ou nenhuma ameaça.
9. Mostrar o alerta de alto risco confirmado e o caminho do snapshot, quando disponível.
10. Usar o filtro por período.
11. Mostrar o skeleton loading e a animação de radar enquanto a telemetria carrega.
12. Usar o layout Orbital Radar como visual principal da apresentação.
13. Mostrar gráficos históricos, resumo de risco, resumo por classe e tabela de detecções.

## Rotas alternativas do dashboard

- `/designs/mission-control` — layout principal, com visão geral equilibrada.
- `/designs/habitat-ops` — layout operacional, com cards críticos na lateral.
- `/designs/orbital-radar` — layout escolhido como principal, com destaque central para status de perigo e skeleton loading animado.
- `/designs/emergency-wall` — layout de alto contraste para alerta emergencial.

Todos usam vermelho como cor primária.

## Placeholders de screenshots

- `docs/screenshots/dashboard-overview.png` — visão geral do layout escolhido.
- `docs/screenshots/latest-detection.png` — cards da última detecção.
- `docs/screenshots/charts.png` — histórico de fire score, smoke score, brilho, contraste e confiança.
- `docs/screenshots/high-risk-snapshot.png` — snapshot de alto risco com fogo/fumaça.

## Placeholder de vídeo de demonstração

Adicionar o link final do vídeo aqui:

```txt
https://example.com/lunarfire-watch-demo
```

## Pontos para apresentação acadêmica

- O Roboflow fornece sinais brutos de classificação por IA.
- A camada de decisão reduz falsos positivos com limiares, suavização temporal e confirmação de estabilidade.
- As métricas do OpenCV tornam a telemetria visual mais explicável.
- O backend em Go valida e persiste os eventos de detecção.
- O SQLite permite consultas históricas sem infraestrutura complexa.
- O dashboard React resume claramente o status de segurança do habitat.
