# Instruções do Agente para o LunarFire Watch

## Contexto do projeto

Você está trabalhando no **LunarFire Watch**, um projeto de visão computacional com identidade espacial limpa.

O projeto simula um sistema visual de segurança para detectar **fogo e fumaça** em ambientes isolados ou extremos, como bases lunares, habitats em Marte, laboratórios, áreas industriais, mineração, construção civil e abrigos remotos.

O projeto usa a trilha de **Visão Computacional**, não a trilha de IoT.

## Stack

Visão Computacional:

- Python
- OpenCV
- NumPy
- Roboflow
- Roboflow Inference SDK ou API hospedada do Roboflow

Backend:

- Go
- Gin
- SQLite
- Goose

Frontend:

- React
- TypeScript
- shadcn/ui
- Tailwind CSS
- Recharts

Comunicação:

- Apenas HTTP REST
- Não usar MQTT

## Regras principais

### 1. Seguir TDD

Use desenvolvimento orientado a testes para toda funcionalidade significativa.

Fluxo esperado:

1. Escrever primeiro um teste que falha.
2. Implementar a menor quantidade de código necessária para passar.
3. Rodar a suíte de testes relevante.
4. Refatorar somente depois que os testes passarem.
5. Manter testes legíveis e focados em comportamento.

Testes mínimos do backend:

- criação de detecção válida
- status de perigo inválido
- nível de risco inválido
- recuperação da detecção mais recente
- filtro por período
- resumo de risco
- resumo por classe de perigo
- resumo de métricas
- detecção de alto risco com `imagePath`
- erros de validação

Testes mínimos do módulo de visão:

- cálculo de brilho
- cálculo de contraste
- cálculo de blur score
- cálculo de edge density
- cálculo de `smokeScore`
- cálculo de `fireScore`
- cálculo de `redOrangeRatio`
- classificação de risco
- geração de payload
- tratamento gracioso de configuração ausente do Roboflow

Testes mínimos do frontend:

- cards da última detecção
- badges de risco
- estados vazios
- estados de erro
- filtro por período
- gráficos históricos
- linhas da tabela de detecções

### 2. Usar commits pequenos e atômicos

Use git durante a implementação. Faça commits pequenos e focados após cada alteração coerente.

Bons exemplos:

```txt
test: add fire smoke validation cases
feat: add hazard detections migration
feat: implement fire smoke detection endpoint
test: cover OpenCV fire color score
feat: add Roboflow fire smoke classifier
feat: render lunar fire dashboard
docs: add fire smoke setup instructions
```

Antes de commitar:

```sh
git status
git diff
```

Rode os testes relevantes antes de cada commit.

### 3. Manter identidade espacial

A identidade deve ser inspirada em missão espacial, mas sem atrapalhar a clareza acadêmica.

Rótulos sugeridos:

- LunarFire Watch
- Mission Control Fire Safety Dashboard
- Habitat Fire & Smoke Monitor
- Fire Risk Level
- Smoke Alert
- Latest Hazard Detection
- Critical Fire Alert
- Fire Safety Telemetry
- Emergency Habitat Monitor

### 4. Fazer perguntas quando requisitos forem pouco claros

Não adivinhe requisitos importantes. Peça esclarecimento quando houver ambiguidade, especialmente sobre:

- credenciais ou tipo de modelo Roboflow
- Roboflow hospedado ou inferência local
- comportamento da API
- mudanças no schema do banco
- layout do frontend
- limiares de classificação
- armazenamento de snapshots
- deploy
- formato da documentação

### 5. Manter a solução simples

Prefira código simples, sustentável e fácil de demonstrar. Não introduza filas, autenticação, cloud, brokers ou deploy complexo sem solicitação explícita.

## Arquitetura esperada

```txt
lunar-fire-watch/
  agent.md
  backend/
    cmd/
    internal/
      database/
      handlers/
      models/
      routes/
      services/
    migrations/
    go.mod
  vision/
    src/
      main.py
      camera.py
      detector.py
      roboflow_client.py
      opencv_metrics.py
      classifier.py
      payload.py
      config.py
      sender.py
    snapshots/
    requirements.txt
    README.md
  frontend/
    src/
      components/
      pages/
      lib/
      services/
    package.json
  docs/
    architecture.md
    endpoints.md
    setup.md
    computer-vision.md
    roboflow.md
    demonstration.md
```

## Requisitos de visão computacional

O módulo Python deve capturar frames de webcam ou vídeo e usar:

- Roboflow como classificador principal por IA
- OpenCV para métricas explicáveis

Classes permitidas do Roboflow e do sistema:

```txt
Fire
Smoke
None
Smoke and Fire
```

Níveis de risco permitidos:

```txt
low
medium
high
```

Métricas explicáveis:

- `brightness`: média em escala de cinza
- `contrast`: desvio padrão em escala de cinza
- `blurScore`: variância do Laplaciano
- `edgeDensity`: porcentagem de pixels de borda pelo Canny
- `redOrangeRatio`: proporção de pixels vermelho/laranja
- `fireScore`: risco visual de fogo baseado em cores vermelho/laranja e brilho
- `smokeScore`: risco visual de fumaça baseado em baixo contraste, baixa densidade de bordas, pixels acinzentados e desfoque

Mantenha fórmulas simples e documentadas.

## Requisitos do Roboflow

Use Roboflow como modelo de classificação de imagem. O modelo deve ser de **classificação**, não detecção com bounding boxes.

Classes recomendadas:

```txt
Fire
Smoke
None
Smoke and Fire
```

Configuração obrigatória por variáveis de ambiente:

```txt
ROBOFLOW_API_KEY
ROBOFLOW_MODEL_ID
ROBOFLOW_MODEL_VERSION
ROBOFLOW_INFERENCE_URL
```

Não hardcode segredos. Se credenciais estiverem ausentes, falhe graciosamente e explique o que falta.

Fallback opcional: se o Roboflow estiver indisponível, o módulo pode usar heurísticas do OpenCV temporariamente, mas Roboflow deve continuar sendo o classificador principal pretendido.

## Payload de detecção

Endpoint:

```http
POST /api/vision/detections
```

Exemplo:

```json
{
  "deviceId": "lunar-fire-camera-01",
  "hazardStatus": "Smoke and Fire",
  "riskLevel": "high",
  "confidence": 0.94,
  "brightness": 82.5,
  "contrast": 33.2,
  "blurScore": 150.4,
  "smokeScore": 68.5,
  "fireScore": 91.2,
  "redOrangeRatio": 0.28,
  "edgeDensity": 0.11,
  "frameSource": "webcam",
  "modelProvider": "roboflow",
  "capturedAt": "2026-05-30T15:30:00Z"
}
```

Comportamento recomendado:

- processar frames continuamente
- enviar uma detecção a cada 2 a 5 segundos
- enviar imediatamente quando `riskLevel` for `high`
- salvar snapshots de alto risco quando habilitado

## Modelo de risco

- `None` => `low`, salvo se métricas indicarem risco visual claro
- `Smoke` => `medium`
- `Fire` => `high`
- `Smoke and Fire` => `high`

Risco alto tem prioridade sobre médio.

## Requisitos do backend

Endpoints obrigatórios:

```http
POST /api/vision/detections
GET /api/vision/detections/latest
GET /api/vision/detections?from=YYYY-MM-DD&to=YYYY-MM-DD
GET /api/vision/risk-summary?from=YYYY-MM-DD&to=YYYY-MM-DD
GET /api/vision/status-summary?from=YYYY-MM-DD&to=YYYY-MM-DD
GET /api/vision/metrics-summary?from=YYYY-MM-DD&to=YYYY-MM-DD
```

O backend deve:

- validar JSON recebido
- rejeitar `hazardStatus` inválido
- rejeitar `riskLevel` inválido
- persistir detecções válidas no SQLite
- retornar JSON claro
- suportar filtro por período
- recuperar última detecção
- retornar resumos para gráficos

## Banco de dados

Use Goose. Tabela sugerida: `hazard_detections`.

Campos obrigatórios:

```txt
id integer primary key autoincrement
device_id text not null
hazard_status text not null
risk_level text not null
confidence real
brightness real not null
contrast real not null
blur_score real
smoke_score real not null
fire_score real not null
red_orange_ratio real
edge_density real
frame_source text not null
model_provider text not null
image_path text
created_at datetime default current_timestamp
```

## Frontend

O dashboard deve mostrar:

- classe de perigo mais recente
- nível de risco mais recente
- confiança do Roboflow
- brilho, contraste, blur score, edge density
- smoke score
- fire score
- red/orange ratio
- gráficos históricos de smoke score, fire score, brilho, contraste e confiança
- resumo de risco
- resumo por classe (`Fire`, `Smoke`, `None`, `Smoke and Fire`)
- tabela de detecções
- filtro por período
- snapshot de alto risco, se existir

A interface deve parecer um painel limpo de central de missão para segurança contra fogo e fumaça.

## Documentação

Toda documentação deve estar em **português brasileiro** e cobrir:

- problema
- solução proposta
- tecnologias
- arquitetura
- integração Roboflow
- métricas OpenCV
- fluxo de classificação
- endpoints REST
- schema do banco
- setup
- execução do backend
- execução do módulo de visão
- configuração Roboflow
- execução do frontend
- demonstração
- placeholders de screenshots e vídeo

## Definição de pronto

Uma tarefa só está pronta quando:

- testes foram escritos e estão passando
- implementação está completa
- documentação relevante foi atualizada
- commit git foi criado
- código continua simples
- identidade espacial foi mantida
- funcionalidade é fácil de demonstrar
