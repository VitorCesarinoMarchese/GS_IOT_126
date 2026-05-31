# LunarFire Watch

Protótipo de visão computacional para detecção de **fogo e fumaça** em ambientes isolados ou extremos, com identidade de central de missão espacial.

- Classificação por IA com Roboflow (`Fire`, `Smoke`, `None`, `Smoke and Fire`)
- Métricas explicáveis com OpenCV
- Backend em Go + Gin + SQLite + Goose
- Dashboard Mission Control em React com 4 alternativas de layout
- Gráficos históricos, filtro por período, resumos e suporte a snapshots de alto risco

Veja `docs/setup.md` para executar o projeto. O layout principal é o Orbital Radar em `/`; as rotas alternativas continuam disponíveis em `/designs/mission-control`, `/designs/habitat-ops`, `/designs/orbital-radar` e `/designs/emergency-wall`.
