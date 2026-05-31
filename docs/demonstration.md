# Guia de Demonstração

## Objetivo

Apresentar o LunarFire Watch como um protótipo simples de central de missão para detecção visual de fogo e fumaça.

## Roteiro sugerido

1. Iniciar o backend.
2. Iniciar o dashboard React e abrir `/`, que usa o layout Orbital Radar por padrão.
3. Configurar as credenciais do Roboflow.
4. Executar o módulo de visão com webcam ou arquivo de vídeo.
5. Mostrar a atualização da classe de perigo (`Fire`, `Smoke`, `None`, `Smoke and Fire`) e do nível de risco.
6. Explicar a classe retornada pelo Roboflow e as métricas do OpenCV.
7. Simular ou demonstrar cenas com fumaça, fogo, ambos ou nenhuma ameaça.
8. Mostrar o alerta de alto risco e o caminho do snapshot, quando disponível.
9. Usar o filtro por período.
10. Mostrar o skeleton loading e a animação de radar enquanto a telemetria carrega.
11. Usar o layout Orbital Radar como visual principal da apresentação.
12. Mostrar gráficos históricos, resumo de risco, resumo por classe e tabela de detecções.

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

- O Roboflow fornece a classificação por IA.
- As métricas do OpenCV tornam a decisão mais explicável.
- O backend em Go valida e persiste os eventos de detecção.
- O SQLite permite consultas históricas sem infraestrutura complexa.
- O dashboard React resume claramente o status de segurança do habitat.
