# LunarDust Detector Agent Instructions

## Project context

You are working on LunarDust Detector, a computer vision project with a space themed identity.

The project simulates a visual monitoring system for detecting dust, smoke, low visibility, and poor environmental conditions in isolated or extreme environments such as lunar bases, Mars habitats, mining areas, construction sites, laboratories, industrial spaces, and remote shelters.

The project uses the Computer Vision track, not the IoT track.

## Stack

Computer Vision:

- Python
- OpenCV
- NumPy
- Roboflow
- Roboflow Inference SDK or Roboflow hosted API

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

Communication:

- HTTP REST only
- Do not use MQTT

## Core rules

### 1. Follow TDD

Use test driven development for every meaningful feature.

Expected workflow:

1. Write a failing test first.
2. Implement the smallest amount of code needed to pass.
3. Run the relevant test suite.
4. Refactor only after tests pass.
5. Keep tests readable and behavior focused.

Backend tests must cover:

- valid detection creation
- invalid visibility status
- invalid risk level
- latest detection retrieval
- period filtering
- risk summary
- status summary
- metrics summary
- high risk detection with imagePath
- validation errors

Computer vision tests should cover pure logic where possible:

- brightness calculation
- contrast calculation
- blur score calculation
- edge density calculation
- dust score calculation
- risk classification
- payload generation
- graceful handling of missing Roboflow configuration

Frontend tests should cover:

- rendering latest detection cards
- rendering risk badges
- rendering empty states
- rendering error states
- applying period filters
- displaying historical charts
- displaying detection table rows

### 2. Use small atomic git commits

Use git throughout the implementation.

Make small, focused commits after each coherent change.

Good commit examples:

```txt
test: add detection validation cases
feat: add vision detections migration
feat: implement detection creation endpoint
test: cover OpenCV dust score calculation
feat: add Roboflow inference client
feat: render latest visibility cards
docs: add Roboflow setup instructions
```

Avoid large commits that mix unrelated changes.

Before committing, check:

```sh
git status
git diff
```

Run the relevant tests before each commit.

### 3. Keep a space themed project identity

The project should visually and conceptually follow a clean space theme.

Use names, labels, copy, and UI elements inspired by:

- lunar bases
- Mars habitats
- mission control
- environmental telemetry
- surface visibility
- dust storms
- remote operations
- habitat safety
- critical visibility alerts

Suggested labels:

- LunarDust Detector
- Mission Control Dashboard
- Visibility Status
- Dust Risk Level
- Environmental Vision Scan
- Latest Detection
- Critical Visibility Alert
- Lunar Surface Visibility
- Habitat Safety Monitor

Do not make the theme distracting. The system must remain clear, academic, and easy to demonstrate.

### 4. Ask questions when requirements are unclear

Do not guess important requirements.

Ask for clarification when something is ambiguous, especially:

- Roboflow model type or credentials
- whether to use hosted Roboflow or local inference
- backend API behavior
- database schema changes
- frontend layout expectations
- classification thresholds
- snapshot storage
- deployment expectations
- documentation format

When asking questions, be specific and provide options.

Example:

```txt
Should high risk snapshots be stored only as local file paths, or should the backend serve them through a static route?
```

### 5. Keep the solution simple

Prefer simple, maintainable code over overengineering.

The project must be easy to run, explain, and demonstrate.

Do not introduce unnecessary services, queues, authentication, cloud infrastructure, or complex deployment unless explicitly requested.

## Expected architecture

Use this project structure:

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

## Computer vision requirements

Create a Python module that captures frames from a webcam or video file.

The module must use both:

- Roboflow for AI based visibility classification
- OpenCV for explainable visual metrics

Roboflow is the primary classifier.

OpenCV provides supporting metrics that make the result easier to explain in the project presentation.

Allowed visibility statuses:

```txt
clear
low_light
dusty_or_smoky
critical_visibility
```

Allowed risk levels:

```txt
low
medium
high
```

OpenCV metrics:

- brightness
- contrast
- blurScore
- dustScore
- edgeDensity

Recommended calculations:

- brightness: grayscale average pixel intensity
- contrast: grayscale standard deviation
- blurScore: Laplacian variance
- edgeDensity: percentage of Canny edge pixels
- dustScore: combination of low contrast, reduced edge density, abnormal brightness, and blur score

Keep the formulas simple and documented.

## Roboflow requirements

Use Roboflow as an image classification model.

Recommended classes:

```txt
clear
low_light
dusty_or_smoky
critical_visibility
```

The implementation must support configuration through environment variables:

```txt
ROBOFLOW_API_KEY
ROBOFLOW_MODEL_ID
ROBOFLOW_MODEL_VERSION
ROBOFLOW_INFERENCE_URL
```

Do not hardcode secrets.

If Roboflow credentials are missing, fail gracefully and explain what is missing.

Optional fallback:

If Roboflow is unavailable, the Python module may use OpenCV heuristics temporarily, but Roboflow must remain the intended primary classifier.

## Detection payload

The Python module must send detection events to the backend using HTTP REST.

Endpoint:

```http
POST /api/vision/detections
```

Example payload:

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

Recommended behavior:

- process frames continuously
- send one detection every 2 to 5 seconds
- always send immediately when riskLevel is high
- optionally save high risk snapshots

## Risk classification

Risk level low:

- visibilityStatus is clear
- Roboflow confidence is acceptable
- dustScore is low
- brightness and contrast are within normal range

Risk level medium:

- visibilityStatus is low_light
- visibilityStatus is dusty_or_smoky
- dustScore is moderate
- brightness is low
- contrast is low

Risk level high:

- visibilityStatus is critical_visibility
- dustScore is high
- brightness is extremely low
- contrast is extremely low
- Roboflow detects critical visibility with high confidence

High risk takes priority over medium risk.

## Backend requirements

Use Go, Gin, SQLite, and Goose.

Required endpoints:

```http
POST /api/vision/detections
GET /api/vision/detections/latest
GET /api/vision/detections?from=YYYY-MM-DD&to=YYYY-MM-DD
GET /api/vision/risk-summary?from=YYYY-MM-DD&to=YYYY-MM-DD
GET /api/vision/status-summary?from=YYYY-MM-DD&to=YYYY-MM-DD
GET /api/vision/metrics-summary?from=YYYY-MM-DD&to=YYYY-MM-DD
```

The backend must:

- validate incoming JSON
- reject invalid visibilityStatus values
- reject invalid riskLevel values
- store valid detections in SQLite
- return clear JSON responses
- support period filters
- support latest detection retrieval
- support summaries for dashboard charts

## Database requirements

Use Goose migrations.

Create a table named `vision_detections`.

Required fields:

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

## Frontend requirements

Use React, TypeScript, shadcn/ui, Tailwind CSS, and Recharts.

The dashboard must show:

- latest visibility status
- latest risk level
- latest Roboflow confidence
- latest brightness value
- latest contrast value
- latest dust score
- latest blur score
- latest edge density
- historical chart for dust score
- historical chart for brightness
- historical chart for contrast
- historical chart for confidence
- risk summary by level
- status summary by visibility class
- detections table
- period filter using from and to dates
- latest high risk snapshot if available

Suggested components:

- Card
- Badge
- Table
- Alert
- Tabs
- Date input
- LineChart with Recharts
- BarChart with Recharts

The interface should look like a clean mission control dashboard for environmental visibility monitoring.

Do not hardcode fake data in production components.

Mock data may be used only for frontend development if clearly separated.

## Documentation requirements

Create or update documentation covering:

- problem description
- proposed solution
- technologies used
- system architecture
- Roboflow integration
- OpenCV metrics
- computer vision classification flow
- REST endpoints
- database schema
- setup instructions
- how to run the backend
- how to run the vision module
- how to configure Roboflow credentials
- how to run the frontend
- how to demonstrate the project
- screenshot placeholders
- video demonstration placeholder

Keep documentation concise and useful for academic delivery.

## Implementation priorities

Follow this order:

1. Read this agent.md file.
2. Create the project structure.
3. Implement backend tests for detection validation and summaries.
4. Implement the Goose migration.
5. Implement backend models and risk validation.
6. Implement Gin routes and handlers.
7. Implement SQLite persistence.
8. Implement Python OpenCV metrics.
9. Implement Roboflow client.
10. Implement classifier combining Roboflow and OpenCV results.
11. Implement detection payload sender.
12. Test webcam or video file processing.
13. Implement React dashboard.
14. Add charts and period filters.
15. Add risk and status summaries.
16. Add snapshot display if imagePath exists.
17. Update documentation.
18. Run all tests.
19. Make small atomic git commits after coherent changes.

## Definition of done

A task is done only when:

- tests are written and passing
- implementation is complete
- relevant documentation is updated
- git commit is created
- code remains simple and understandable
- project keeps the space themed identity
- the feature is easy to demonstrate
