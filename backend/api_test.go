package backend_test

import (
	"bytes"
	"encoding/json"
	"fmt"
	"net/http"
	"net/http/httptest"
	"testing"
	"time"

	"github.com/gin-gonic/gin"

	"lunar-fire-watch/backend/internal/database"
	"lunar-fire-watch/backend/internal/routes"
)

type detectionDTO struct {
	ID             int64    `json:"id"`
	DeviceID       string   `json:"deviceId"`
	HazardStatus   string   `json:"hazardStatus"`
	RiskLevel      string   `json:"riskLevel"`
	Confidence     *float64 `json:"confidence"`
	Brightness     float64  `json:"brightness"`
	Contrast       float64  `json:"contrast"`
	BlurScore      *float64 `json:"blurScore"`
	SmokeScore     float64  `json:"smokeScore"`
	FireScore      float64  `json:"fireScore"`
	RedOrangeRatio *float64 `json:"redOrangeRatio"`
	EdgeDensity    *float64 `json:"edgeDensity"`
	FrameSource    string   `json:"frameSource"`
	ModelProvider  string   `json:"modelProvider"`
	ImagePath      *string  `json:"imagePath"`
	CreatedAt      string   `json:"createdAt"`
}

type singleDetectionResponse struct {
	Data    detectionDTO      `json:"data"`
	Error   string            `json:"error"`
	Details map[string]string `json:"details"`
}

type nullableDetectionResponse struct {
	Data  *detectionDTO `json:"data"`
	Error string        `json:"error"`
}

type listDetectionResponse struct {
	Data []detectionDTO `json:"data"`
}

type countDTO struct {
	Key          string `json:"key"`
	RiskLevel    string `json:"riskLevel,omitempty"`
	HazardStatus string `json:"hazardStatus,omitempty"`
	Count        int    `json:"count"`
}

type countResponse struct {
	Data []countDTO `json:"data"`
}

type metricsSummaryResponse struct {
	Data struct {
		AverageBrightness     float64 `json:"averageBrightness"`
		AverageContrast       float64 `json:"averageContrast"`
		AverageBlurScore      float64 `json:"averageBlurScore"`
		AverageSmokeScore     float64 `json:"averageSmokeScore"`
		AverageFireScore      float64 `json:"averageFireScore"`
		AverageRedOrangeRatio float64 `json:"averageRedOrangeRatio"`
		AverageEdgeDensity    float64 `json:"averageEdgeDensity"`
		Count                 int     `json:"count"`
	} `json:"data"`
}

func newTestRouter(t *testing.T) *gin.Engine {
	t.Helper()
	gin.SetMode(gin.TestMode)

	dsn := fmt.Sprintf("file:lunar_fire_test_%d?mode=memory&cache=shared", time.Now().UnixNano())
	db, err := database.Open(dsn)
	if err != nil {
		t.Fatalf("open test database: %v", err)
	}
	t.Cleanup(func() { _ = db.Close() })

	if err := database.Migrate(db, database.MigrationsDir()); err != nil {
		t.Fatalf("migrate test database: %v", err)
	}

	return routes.NewRouter(db)
}

func postDetection(t *testing.T, router http.Handler, payload string) *httptest.ResponseRecorder {
	t.Helper()
	return request(t, router, http.MethodPost, "/api/vision/detections", payload)
}

func request(t *testing.T, router http.Handler, method, path, payload string) *httptest.ResponseRecorder {
	t.Helper()
	req := httptest.NewRequest(method, path, bytes.NewBufferString(payload))
	req.Header.Set("Content-Type", "application/json")
	rr := httptest.NewRecorder()
	router.ServeHTTP(rr, req)
	return rr
}

func decodeJSON[T any](t *testing.T, rr *httptest.ResponseRecorder) T {
	t.Helper()
	var out T
	if err := json.Unmarshal(rr.Body.Bytes(), &out); err != nil {
		t.Fatalf("decode response %q: %v", rr.Body.String(), err)
	}
	return out
}

func validPayload(overrides map[string]any) string {
	payload := map[string]any{
		"deviceId":       "lunar-fire-camera-01",
		"hazardStatus":   "Smoke",
		"riskLevel":      "medium",
		"confidence":     0.91,
		"brightness":     82.5,
		"contrast":       33.2,
		"blurScore":      150.4,
		"smokeScore":     68.5,
		"fireScore":      12.4,
		"redOrangeRatio": 0.03,
		"edgeDensity":    0.11,
		"frameSource":    "webcam",
		"modelProvider":  "roboflow",
		"capturedAt":     "2026-05-30T15:30:00Z",
	}
	for key, value := range overrides {
		payload[key] = value
	}
	encoded, _ := json.Marshal(payload)
	return string(encoded)
}

func TestCreateDetectionStoresValidFireSmokePayload(t *testing.T) {
	router := newTestRouter(t)

	rr := postDetection(t, router, validPayload(nil))

	if rr.Code != http.StatusCreated {
		t.Fatalf("expected 201, got %d: %s", rr.Code, rr.Body.String())
	}
	body := decodeJSON[singleDetectionResponse](t, rr)
	if body.Data.ID == 0 {
		t.Fatalf("expected generated id")
	}
	if body.Data.HazardStatus != "Smoke" || body.Data.RiskLevel != "medium" {
		t.Fatalf("unexpected detection: %+v", body.Data)
	}
	if body.Data.SmokeScore != 68.5 || body.Data.FireScore != 12.4 {
		t.Fatalf("expected fire/smoke metrics, got %+v", body.Data)
	}
}

func TestCreateDetectionRejectsInvalidHazardStatus(t *testing.T) {
	router := newTestRouter(t)

	rr := postDetection(t, router, validPayload(map[string]any{"hazardStatus": "Dust"}))

	if rr.Code != http.StatusBadRequest {
		t.Fatalf("expected 400, got %d", rr.Code)
	}
	body := decodeJSON[singleDetectionResponse](t, rr)
	if body.Details["hazardStatus"] == "" {
		t.Fatalf("expected hazardStatus validation detail, got %+v", body)
	}
}

func TestCreateDetectionRejectsInvalidRiskLevel(t *testing.T) {
	router := newTestRouter(t)

	rr := postDetection(t, router, validPayload(map[string]any{"riskLevel": "severe"}))

	if rr.Code != http.StatusBadRequest {
		t.Fatalf("expected 400, got %d", rr.Code)
	}
	body := decodeJSON[singleDetectionResponse](t, rr)
	if body.Details["riskLevel"] == "" {
		t.Fatalf("expected riskLevel validation detail, got %+v", body)
	}
}

func TestLatestDetectionReturnsNullWhenNoDataExists(t *testing.T) {
	router := newTestRouter(t)

	rr := request(t, router, http.MethodGet, "/api/vision/detections/latest", "")

	if rr.Code != http.StatusOK {
		t.Fatalf("expected 200 with null data, got %d: %s", rr.Code, rr.Body.String())
	}
	body := decodeJSON[nullableDetectionResponse](t, rr)
	if body.Data != nil || body.Error != "" {
		t.Fatalf("expected null latest detection without error, got %+v", body)
	}
}

func TestLatestDetectionRetrieval(t *testing.T) {
	router := newTestRouter(t)
	postDetection(t, router, validPayload(map[string]any{"hazardStatus": "None", "riskLevel": "low", "capturedAt": "2026-05-29T10:00:00Z"}))
	postDetection(t, router, validPayload(map[string]any{"hazardStatus": "Smoke and Fire", "riskLevel": "high", "capturedAt": "2026-05-30T10:00:00Z"}))

	rr := request(t, router, http.MethodGet, "/api/vision/detections/latest", "")

	if rr.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d: %s", rr.Code, rr.Body.String())
	}
	body := decodeJSON[singleDetectionResponse](t, rr)
	if body.Data.HazardStatus != "Smoke and Fire" || body.Data.RiskLevel != "high" {
		t.Fatalf("expected latest high smoke and fire detection, got %+v", body.Data)
	}
}

func TestDetectionsCanBeFilteredByPeriod(t *testing.T) {
	router := newTestRouter(t)
	postDetection(t, router, validPayload(map[string]any{"capturedAt": "2026-05-29T23:59:00Z"}))
	postDetection(t, router, validPayload(map[string]any{"capturedAt": "2026-05-30T12:00:00Z", "smokeScore": 55.0}))
	postDetection(t, router, validPayload(map[string]any{"capturedAt": "2026-05-31T00:01:00Z"}))

	rr := request(t, router, http.MethodGet, "/api/vision/detections?from=2026-05-30&to=2026-05-30", "")

	if rr.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d: %s", rr.Code, rr.Body.String())
	}
	body := decodeJSON[listDetectionResponse](t, rr)
	if len(body.Data) != 1 {
		t.Fatalf("expected one detection for selected period, got %d: %+v", len(body.Data), body.Data)
	}
	if body.Data[0].SmokeScore != 55.0 {
		t.Fatalf("expected filtered detection smokeScore 55, got %+v", body.Data[0])
	}
}

func TestRiskSummaryGroupsDetectionsByRiskLevel(t *testing.T) {
	router := newTestRouter(t)
	postDetection(t, router, validPayload(map[string]any{"riskLevel": "low", "hazardStatus": "None", "capturedAt": "2026-05-30T08:00:00Z"}))
	postDetection(t, router, validPayload(map[string]any{"riskLevel": "medium", "hazardStatus": "Smoke", "capturedAt": "2026-05-30T09:00:00Z"}))
	postDetection(t, router, validPayload(map[string]any{"riskLevel": "medium", "hazardStatus": "Smoke", "capturedAt": "2026-05-30T10:00:00Z"}))
	postDetection(t, router, validPayload(map[string]any{"riskLevel": "high", "hazardStatus": "Fire", "capturedAt": "2026-05-31T10:00:00Z"}))

	rr := request(t, router, http.MethodGet, "/api/vision/risk-summary?from=2026-05-30&to=2026-05-30", "")

	if rr.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d: %s", rr.Code, rr.Body.String())
	}
	counts := countMap(decodeJSON[countResponse](t, rr).Data)
	if counts["low"] != 1 || counts["medium"] != 2 || counts["high"] != 0 {
		t.Fatalf("unexpected risk summary: %+v", counts)
	}
}

func TestStatusSummaryGroupsDetectionsByHazardStatus(t *testing.T) {
	router := newTestRouter(t)
	postDetection(t, router, validPayload(map[string]any{"hazardStatus": "None", "riskLevel": "low"}))
	postDetection(t, router, validPayload(map[string]any{"hazardStatus": "Smoke"}))
	postDetection(t, router, validPayload(map[string]any{"hazardStatus": "Smoke"}))

	rr := request(t, router, http.MethodGet, "/api/vision/status-summary", "")

	if rr.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d: %s", rr.Code, rr.Body.String())
	}
	counts := countMap(decodeJSON[countResponse](t, rr).Data)
	if counts["None"] != 1 || counts["Smoke"] != 2 || counts["Fire"] != 0 || counts["Smoke and Fire"] != 0 {
		t.Fatalf("unexpected hazard summary: %+v", counts)
	}
}

func TestMetricsSummaryReturnsAveragesForSelectedPeriod(t *testing.T) {
	router := newTestRouter(t)
	postDetection(t, router, validPayload(map[string]any{"brightness": 40.0, "contrast": 10.0, "blurScore": 100.0, "smokeScore": 50.0, "fireScore": 10.0, "redOrangeRatio": 0.10, "edgeDensity": 0.10, "capturedAt": "2026-05-30T08:00:00Z"}))
	postDetection(t, router, validPayload(map[string]any{"brightness": 60.0, "contrast": 30.0, "blurScore": 200.0, "smokeScore": 70.0, "fireScore": 30.0, "redOrangeRatio": 0.20, "edgeDensity": 0.20, "capturedAt": "2026-05-30T09:00:00Z"}))
	postDetection(t, router, validPayload(map[string]any{"brightness": 100.0, "contrast": 100.0, "blurScore": 900.0, "smokeScore": 5.0, "fireScore": 2.0, "redOrangeRatio": 0.90, "edgeDensity": 0.90, "capturedAt": "2026-05-31T09:00:00Z"}))

	rr := request(t, router, http.MethodGet, "/api/vision/metrics-summary?from=2026-05-30&to=2026-05-30", "")

	if rr.Code != http.StatusOK {
		t.Fatalf("expected 200, got %d: %s", rr.Code, rr.Body.String())
	}
	body := decodeJSON[metricsSummaryResponse](t, rr)
	if body.Data.Count != 2 || body.Data.AverageBrightness != 50.0 || body.Data.AverageContrast != 20.0 || body.Data.AverageBlurScore != 150.0 || body.Data.AverageSmokeScore != 60.0 || body.Data.AverageFireScore != 20.0 || body.Data.AverageRedOrangeRatio != 0.15 || body.Data.AverageEdgeDensity != 0.15 {
		t.Fatalf("unexpected metrics summary: %+v", body.Data)
	}
}

func TestHighRiskDetectionStoresImagePath(t *testing.T) {
	router := newTestRouter(t)
	imagePath := "snapshots/high-risk-2026-05-30-153000.jpg"

	rr := postDetection(t, router, validPayload(map[string]any{"hazardStatus": "Fire", "riskLevel": "high", "imagePath": imagePath}))

	if rr.Code != http.StatusCreated {
		t.Fatalf("expected 201, got %d: %s", rr.Code, rr.Body.String())
	}
	body := decodeJSON[singleDetectionResponse](t, rr)
	if body.Data.ImagePath == nil || *body.Data.ImagePath != imagePath {
		t.Fatalf("expected image path %q, got %+v", imagePath, body.Data.ImagePath)
	}
}

func TestCreateDetectionReturnsValidationErrorsForMissingFields(t *testing.T) {
	router := newTestRouter(t)

	rr := postDetection(t, router, `{"hazardStatus":"None","riskLevel":"low"}`)

	if rr.Code != http.StatusBadRequest {
		t.Fatalf("expected 400, got %d", rr.Code)
	}
	body := decodeJSON[singleDetectionResponse](t, rr)
	if body.Error == "" || body.Details["deviceId"] == "" || body.Details["brightness"] == "" || body.Details["smokeScore"] == "" || body.Details["fireScore"] == "" {
		t.Fatalf("expected field validation details, got %+v", body)
	}
}

func countMap(items []countDTO) map[string]int {
	out := map[string]int{}
	for _, item := range items {
		key := item.Key
		if key == "" {
			if item.RiskLevel != "" {
				key = item.RiskLevel
			} else {
				key = item.HazardStatus
			}
		}
		out[key] = item.Count
	}
	return out
}
