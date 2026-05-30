package services

import (
	"context"
	"database/sql"
	"errors"
	"fmt"
	"math"
	"strings"
	"time"

	"lunar-dust-detector/backend/internal/models"
)

var ErrNotFound = errors.New("detection not found")

type PeriodFilter struct {
	From *time.Time
	To   *time.Time
}

type DetectionService struct {
	db  *sql.DB
	now func() time.Time
}

func NewDetectionService(db *sql.DB) *DetectionService {
	return &DetectionService{db: db, now: func() time.Time { return time.Now().UTC() }}
}

func (service *DetectionService) Create(ctx context.Context, request models.CreateDetectionRequest) (models.Detection, map[string]string, error) {
	if validationErrors := request.Validate(); len(validationErrors) > 0 {
		return models.Detection{}, validationErrors, nil
	}

	detection := request.ToDetection(service.now())
	createdAt := formatTime(detection.CreatedAt)

	result, err := service.db.ExecContext(ctx, `
INSERT INTO vision_detections (
    device_id, visibility_status, risk_level, confidence, brightness, contrast,
    blur_score, dust_score, edge_density, frame_source, model_provider, image_path, created_at
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
		detection.DeviceID,
		detection.VisibilityStatus,
		detection.RiskLevel,
		nullableFloat(detection.Confidence),
		detection.Brightness,
		detection.Contrast,
		nullableFloat(detection.BlurScore),
		detection.DustScore,
		nullableFloat(detection.EdgeDensity),
		detection.FrameSource,
		detection.ModelProvider,
		nullableString(detection.ImagePath),
		createdAt,
	)
	if err != nil {
		return models.Detection{}, nil, err
	}

	id, err := result.LastInsertId()
	if err != nil {
		return models.Detection{}, nil, err
	}
	return service.GetByID(ctx, id)
}

func (service *DetectionService) GetByID(ctx context.Context, id int64) (models.Detection, map[string]string, error) {
	row := service.db.QueryRowContext(ctx, selectDetectionSQL()+" WHERE id = ?", id)
	detection, err := scanDetection(row)
	if err != nil {
		return models.Detection{}, nil, err
	}
	return detection, nil, nil
}

func (service *DetectionService) Latest(ctx context.Context) (models.Detection, error) {
	row := service.db.QueryRowContext(ctx, selectDetectionSQL()+" ORDER BY created_at DESC, id DESC LIMIT 1")
	detection, err := scanDetection(row)
	if errors.Is(err, sql.ErrNoRows) {
		return models.Detection{}, ErrNotFound
	}
	return detection, err
}

func (service *DetectionService) List(ctx context.Context, filter PeriodFilter) ([]models.Detection, error) {
	where, args := buildPeriodWhere(filter)
	query := selectDetectionSQL() + where + " ORDER BY created_at DESC, id DESC"
	rows, err := service.db.QueryContext(ctx, query, args...)
	if err != nil {
		return nil, err
	}
	defer rows.Close()

	detections := []models.Detection{}
	for rows.Next() {
		detection, err := scanDetection(rows)
		if err != nil {
			return nil, err
		}
		detections = append(detections, detection)
	}
	return detections, rows.Err()
}

func (service *DetectionService) RiskSummary(ctx context.Context, filter PeriodFilter) ([]models.CountSummary, error) {
	counts, err := service.countBy(ctx, "risk_level", filter)
	if err != nil {
		return nil, err
	}
	items := make([]models.CountSummary, 0, len(models.AllowedRiskLevels))
	for _, level := range models.AllowedRiskLevels {
		items = append(items, models.CountSummary{Key: level, RiskLevel: level, Count: counts[level]})
	}
	return items, nil
}

func (service *DetectionService) StatusSummary(ctx context.Context, filter PeriodFilter) ([]models.CountSummary, error) {
	counts, err := service.countBy(ctx, "visibility_status", filter)
	if err != nil {
		return nil, err
	}
	items := make([]models.CountSummary, 0, len(models.AllowedVisibilityStatuses))
	for _, status := range models.AllowedVisibilityStatuses {
		items = append(items, models.CountSummary{Key: status, VisibilityStatus: status, Count: counts[status]})
	}
	return items, nil
}

func (service *DetectionService) MetricsSummary(ctx context.Context, filter PeriodFilter) (models.MetricsSummary, error) {
	where, args := buildPeriodWhere(filter)
	row := service.db.QueryRowContext(ctx, `
SELECT
    COUNT(*),
    AVG(brightness),
    AVG(contrast),
    AVG(blur_score),
    AVG(dust_score),
    AVG(edge_density)
FROM vision_detections`+where, args...)

	var count int
	var brightness, contrast, blur, dust, edge sql.NullFloat64
	if err := row.Scan(&count, &brightness, &contrast, &blur, &dust, &edge); err != nil {
		return models.MetricsSummary{}, err
	}

	return models.MetricsSummary{
		AverageBrightness:  roundMetric(nullFloatValue(brightness)),
		AverageContrast:    roundMetric(nullFloatValue(contrast)),
		AverageBlurScore:   roundMetric(nullFloatValue(blur)),
		AverageDustScore:   roundMetric(nullFloatValue(dust)),
		AverageEdgeDensity: roundMetric(nullFloatValue(edge)),
		Count:              count,
	}, nil
}

func (service *DetectionService) countBy(ctx context.Context, column string, filter PeriodFilter) (map[string]int, error) {
	where, args := buildPeriodWhere(filter)
	query := fmt.Sprintf("SELECT %s, COUNT(*) FROM vision_detections%s GROUP BY %s", column, where, column)
	rows, err := service.db.QueryContext(ctx, query, args...)
	if err != nil {
		return nil, err
	}
	defer rows.Close()

	counts := map[string]int{}
	for rows.Next() {
		var key string
		var count int
		if err := rows.Scan(&key, &count); err != nil {
			return nil, err
		}
		counts[key] = count
	}
	return counts, rows.Err()
}

func selectDetectionSQL() string {
	return `SELECT id, device_id, visibility_status, risk_level, confidence, brightness, contrast,
    blur_score, dust_score, edge_density, frame_source, model_provider, image_path, created_at
FROM vision_detections`
}

type scanner interface {
	Scan(dest ...any) error
}

func scanDetection(row scanner) (models.Detection, error) {
	var detection models.Detection
	var confidence, blurScore, edgeDensity sql.NullFloat64
	var imagePath sql.NullString
	var createdAt string

	if err := row.Scan(
		&detection.ID,
		&detection.DeviceID,
		&detection.VisibilityStatus,
		&detection.RiskLevel,
		&confidence,
		&detection.Brightness,
		&detection.Contrast,
		&blurScore,
		&detection.DustScore,
		&edgeDensity,
		&detection.FrameSource,
		&detection.ModelProvider,
		&imagePath,
		&createdAt,
	); err != nil {
		return models.Detection{}, err
	}

	detection.Confidence = floatPtrFromNull(confidence)
	detection.BlurScore = floatPtrFromNull(blurScore)
	detection.EdgeDensity = floatPtrFromNull(edgeDensity)
	detection.ImagePath = stringPtrFromNull(imagePath)
	detection.CreatedAt = parseDBTime(createdAt)
	return detection, nil
}

func buildPeriodWhere(filter PeriodFilter) (string, []any) {
	clauses := []string{}
	args := []any{}
	if filter.From != nil {
		clauses = append(clauses, "created_at >= ?")
		args = append(args, formatTime(*filter.From))
	}
	if filter.To != nil {
		clauses = append(clauses, "created_at < ?")
		args = append(args, formatTime(*filter.To))
	}
	if len(clauses) == 0 {
		return "", args
	}
	return " WHERE " + strings.Join(clauses, " AND "), args
}

func nullableFloat(value *float64) any {
	if value == nil {
		return nil
	}
	return *value
}

func nullableString(value *string) any {
	if value == nil || *value == "" {
		return nil
	}
	return *value
}

func floatPtrFromNull(value sql.NullFloat64) *float64 {
	if !value.Valid {
		return nil
	}
	out := value.Float64
	return &out
}

func stringPtrFromNull(value sql.NullString) *string {
	if !value.Valid {
		return nil
	}
	out := value.String
	return &out
}

func nullFloatValue(value sql.NullFloat64) float64 {
	if !value.Valid {
		return 0
	}
	return value.Float64
}

func roundMetric(value float64) float64 {
	return math.Round(value*10000) / 10000
}

func formatTime(value time.Time) string {
	return value.UTC().Format(time.RFC3339)
}

func parseDBTime(value string) time.Time {
	layouts := []string{time.RFC3339, "2006-01-02 15:04:05", "2006-01-02T15:04:05Z07:00"}
	for _, layout := range layouts {
		if parsed, err := time.Parse(layout, value); err == nil {
			return parsed.UTC()
		}
	}
	return time.Time{}
}
