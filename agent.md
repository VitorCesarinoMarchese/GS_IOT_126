# Instruções do Agente para o LunarDust Detector

## Contexto do projeto

Você está trabalhando no LunarDust Detector, um projeto de visão computacional com identidade temática espacial.

O projeto simula um sistema de monitoramento visual para detectar poeira, fumaça, baixa visibilidade e condições ambientais ruins em ambientes isolados ou extremos, como bases lunares, habitats em Marte, áreas de mineração, canteiros de obra, laboratórios, espaços industriais e abrigos remotos.

O projeto usa a trilha de Visão Computacional, não a trilha de IoT.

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
5. Manter os testes legíveis e focados em comportamento.

Os testes do backend devem cobrir:

- criação de detecção válida
- status de visibilidade inválido
- nível de risco inválido
- recuperação da detecção mais recente
- filtro por período
- resumo de risco
- resumo de status
- resumo de métricas
- detecção de alto risco com imagePath
- erros de validação

Os testes de visão computacional devem cobrir lógica pura quando possível:

- cálculo de brilho
- cálculo de contraste
- cálculo de blur score
- cálculo de edge density
- cálculo de dust score
- classificação de risco
- geração de payload
- tratamento gracioso de configuração ausente do Roboflow

Os testes do frontend devem cobrir:

- renderização dos cards da última detecção
- renderização dos badges de risco
- renderização de estados vazios
- renderização de estados de erro
- aplicação de filtros por período
- exibição de gráficos históricos
- exibição de linhas na tabela de detecções

### 2. Usar commits pequenos e atômicos

Use git durante toda a implementação.

Faça commits pequenos e focados depois de cada alteração coerente.

Bons exemplos de commit:

```txt
test: add detection validation cases
feat: add vision detections migration
feat: implement detection creation endpoint
test: cover OpenCV dust score calculation
feat: add Roboflow inference client
feat: render latest visibility cards
docs: add Roboflow setup instructions
```

Evite commits grandes que misturam alterações não relacionadas.

Antes de commitar, verifique:

```sh
git status
git diff
```

Rode os testes relevantes antes de cada commit.

### 3. Manter identidade espacial no projeto

O projeto deve seguir uma identidade visual e conceitual limpa com tema espacial.

Use nomes, rótulos, textos e elementos de UI inspirados em:

- bases lunares
- habitats em Marte
- central de missão
- telemetria ambiental
- visibilidade de superfície
- tempestades de poeira
- operações remotas
- segurança de habitat
- alertas críticos de visibilidade

Rótulos sugeridos:

- LunarDust Detector
- Mission Control Dashboard
- Visibility Status
- Dust Risk Level
- Environmental Vision Scan
- Latest Detection
- Critical Visibility Alert
- Lunar Surface Visibility
- Habitat Safety Monitor

Não torne o tema distrativo. O sistema deve continuar claro, acadêmico e fácil de demonstrar.

### 4. Fazer perguntas quando os requisitos forem pouco claros

Não adivinhe requisitos importantes.

Peça esclarecimento quando algo estiver ambíguo, especialmente:

- tipo de modelo ou credenciais do Roboflow
- uso de Roboflow hospedado ou inferência local
- comportamento da API do backend
- mudanças no schema do banco de dados
- expectativas de layout do frontend
- limiares de classificação
- armazenamento de snapshots
- expectativas de deploy
- formato da documentação

Ao perguntar, seja específico e ofereça opções.

Exemplo:

```txt
Os snapshots de alto risco devem ser armazenados apenas como caminhos locais, ou o backend deve servi-los por uma rota estática?
```

### 5. Manter a solução simples

Prefira código simples e sustentável em vez de overengineering.

O projeto deve ser fácil de executar, explicar e demonstrar.

Não introduza serviços, filas, autenticação, infraestrutura cloud ou deploy complexo sem solicitação explícita.

## Arquitetura esperada

Use esta estrutura de projeto:

```txt
lunar-dust-detector/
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

Crie um módulo Python que capture frames de uma webcam ou arquivo de vídeo.

O módulo deve usar ambos:

- Roboflow para classificação de visibilidade baseada em IA
- OpenCV para métricas visuais explicáveis

O Roboflow é o classificador principal.

O OpenCV fornece métricas de apoio para facilitar a explicação do resultado na apresentação do projeto.

Status de visibilidade permitidos:

```txt
clear
low_light
dusty_or_smoky
critical_visibility
```

Níveis de risco permitidos:

```txt
low
medium
high
```

Métricas do OpenCV:

- brightness
- contrast
- blurScore
- dustScore
- edgeDensity

Cálculos recomendados:

- brightness: média da intensidade dos pixels em escala de cinza
- contrast: desvio padrão dos valores em escala de cinza
- blurScore: variância do Laplaciano
- edgeDensity: porcentagem de pixels de borda pelo Canny
- dustScore: combinação de baixo contraste, baixa densidade de bordas, brilho anormal e blur score

Mantenha as fórmulas simples e documentadas.

## Requisitos do Roboflow

Use Roboflow como modelo de classificação de imagem.

Classes recomendadas:

```txt
clear
low_light
dusty_or_smoky
critical_visibility
```

A implementação deve suportar configuração por variáveis de ambiente:

```txt
ROBOFLOW_API_KEY
ROBOFLOW_MODEL_ID
ROBOFLOW_MODEL_VERSION
ROBOFLOW_INFERENCE_URL
```

Não hardcode segredos.

Se as credenciais do Roboflow estiverem ausentes, falhe graciosamente e explique o que está faltando.

Fallback opcional:

Se o Roboflow estiver indisponível, o módulo Python pode usar heurísticas do OpenCV temporariamente, mas o Roboflow deve continuar sendo o classificador principal pretendido.

## Payload de detecção

O módulo Python deve enviar eventos de detecção ao backend usando HTTP REST.

Endpoint:

```http
POST /api/vision/detections
```

Exemplo de payload:

```json
{
  "deviceId": "lunar-dust-camera-01",
  "visibilityStatus": "dusty_or_smoky",
  "riskLevel": "medium",
  "confidence": 0.91,
  "brightness": 42.5,
  "contrast": 18.7,
  "blurScore": 120.3,
  "dustScore": 71.2,
  "edgeDensity": 0.14,
  "frameSource": "webcam",
  "modelProvider": "roboflow",
  "capturedAt": "2026-05-30T15:30:00Z"
}
```

Comportamento recomendado:

- processar frames continuamente
- enviar uma detecção a cada 2 a 5 segundos
- enviar imediatamente quando `riskLevel` for `high`
- opcionalmente salvar snapshots de alto risco

## Classificação de risco

Nível de risco `low`:

- `visibilityStatus` é `clear`
- confiança do Roboflow é aceitável
- `dustScore` é baixo
- brilho e contraste estão em faixa normal

Nível de risco `medium`:

- `visibilityStatus` é `low_light`
- `visibilityStatus` é `dusty_or_smoky`
- `dustScore` é moderado
- brilho é baixo
- contraste é baixo

Nível de risco `high`:

- `visibilityStatus` é `critical_visibility`
- `dustScore` é alto
- brilho é extremamente baixo
- contraste é extremamente baixo
- Roboflow detecta visibilidade crítica com alta confiança

Risco alto tem prioridade sobre risco médio.

## Requisitos do backend

Use Go, Gin, SQLite e Goose.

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
- rejeitar valores inválidos de `visibilityStatus`
- rejeitar valores inválidos de `riskLevel`
- armazenar detecções válidas no SQLite
- retornar respostas JSON claras
- suportar filtros por período
- suportar recuperação da última detecção
- suportar resumos para gráficos do dashboard

## Requisitos do banco de dados

Use migrations com Goose.

Crie uma tabela chamada `vision_detections`.

Campos obrigatórios:

```txt
id integer primary key autoincrement
device_id text not null
visibility_status text not null
risk_level text not null
confidence real
brightness real not null
contrast real not null
blur_score real
dust_score real not null
edge_density real
frame_source text not null
model_provider text not null
image_path text
created_at datetime default current_timestamp
```

## Requisitos do frontend

Use React, TypeScript, shadcn/ui, Tailwind CSS e Recharts.

O dashboard deve mostrar:

- status de visibilidade mais recente
- nível de risco mais recente
- confiança mais recente do Roboflow
- valor mais recente de brilho
- valor mais recente de contraste
- dust score mais recente
- blur score mais recente
- edge density mais recente
- gráfico histórico de dust score
- gráfico histórico de brilho
- gráfico histórico de contraste
- gráfico histórico de confiança
- resumo de risco por nível
- resumo de status por classe de visibilidade
- tabela de detecções
- filtro por período usando datas `from` e `to`
- snapshot de alto risco mais recente, se existir

Componentes sugeridos:

- Card
- Badge
- Table
- Alert
- Tabs
- Date input
- LineChart com Recharts
- BarChart com Recharts

A interface deve parecer uma central de missão limpa para monitoramento de visibilidade ambiental.

Não hardcode dados falsos em componentes de produção.

Dados mockados só podem ser usados para desenvolvimento do frontend se estiverem claramente separados.

## Requisitos de documentação

Crie ou atualize a documentação cobrindo:

- descrição do problema
- solução proposta
- tecnologias usadas
- arquitetura do sistema
- integração com Roboflow
- métricas do OpenCV
- fluxo de classificação de visão computacional
- endpoints REST
- schema do banco de dados
- instruções de setup
- como rodar o backend
- como rodar o módulo de visão
- como configurar credenciais do Roboflow
- como rodar o frontend
- como demonstrar o projeto
- placeholders de screenshots
- placeholder de vídeo de demonstração

Mantenha a documentação concisa e útil para entrega acadêmica.

## Prioridades de implementação

Siga esta ordem:

1. Ler este arquivo `agent.md`.
2. Criar a estrutura do projeto.
3. Implementar testes do backend para validação de detecção e resumos.
4. Implementar a migration do Goose.
5. Implementar modelos do backend e validação de risco.
6. Implementar rotas e handlers Gin.
7. Implementar persistência SQLite.
8. Implementar métricas OpenCV em Python.
9. Implementar cliente Roboflow.
10. Implementar classificador combinando Roboflow e OpenCV.
11. Implementar envio de payload de detecção.
12. Testar processamento de webcam ou arquivo de vídeo.
13. Implementar dashboard React.
14. Adicionar gráficos e filtros por período.
15. Adicionar resumos de risco e status.
16. Adicionar exibição de snapshot se `imagePath` existir.
17. Atualizar documentação.
18. Rodar todos os testes.
19. Fazer pequenos commits atômicos após alterações coerentes.

## Definição de pronto

Uma tarefa só está pronta quando:

- testes foram escritos e estão passando
- implementação está completa
- documentação relevante foi atualizada
- commit git foi criado
- o código continua simples e compreensível
- o projeto mantém a identidade espacial
- a funcionalidade é fácil de demonstrar
