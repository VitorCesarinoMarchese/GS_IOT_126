package handlers

import (
	"errors"
	"net/http"
	"time"

	"github.com/gin-gonic/gin"

	"lunar-dust-detector/backend/internal/models"
	"lunar-dust-detector/backend/internal/services"
)

type VisionHandler struct {
	service *services.DetectionService
}

func NewVisionHandler(service *services.DetectionService) *VisionHandler {
	return &VisionHandler{service: service}
}

func (handler *VisionHandler) CreateDetection(c *gin.Context) {
	var request models.CreateDetectionRequest
	if err := c.ShouldBindJSON(&request); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{
			"error":   "invalid detection payload",
			"details": map[string]string{"json": err.Error()},
		})
		return
	}

	detection, validationErrors, err := handler.service.Create(c.Request.Context(), request)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "could not store detection"})
		return
	}
	if len(validationErrors) > 0 {
		c.JSON(http.StatusBadRequest, gin.H{
			"error":   "detection validation failed",
			"details": validationErrors,
		})
		return
	}

	c.JSON(http.StatusCreated, gin.H{"data": detection})
}

func (handler *VisionHandler) LatestDetection(c *gin.Context) {
	detection, err := handler.service.Latest(c.Request.Context())
	if errors.Is(err, services.ErrNotFound) {
		c.JSON(http.StatusNotFound, gin.H{"error": "no detections found"})
		return
	}
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "could not load latest detection"})
		return
	}
	c.JSON(http.StatusOK, gin.H{"data": detection})
}

func (handler *VisionHandler) ListDetections(c *gin.Context) {
	filter, ok := parsePeriodFilter(c)
	if !ok {
		return
	}
	detections, err := handler.service.List(c.Request.Context(), filter)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "could not list detections"})
		return
	}
	c.JSON(http.StatusOK, gin.H{"data": detections})
}

func (handler *VisionHandler) RiskSummary(c *gin.Context) {
	filter, ok := parsePeriodFilter(c)
	if !ok {
		return
	}
	summary, err := handler.service.RiskSummary(c.Request.Context(), filter)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "could not load risk summary"})
		return
	}
	c.JSON(http.StatusOK, gin.H{"data": summary})
}

func (handler *VisionHandler) StatusSummary(c *gin.Context) {
	filter, ok := parsePeriodFilter(c)
	if !ok {
		return
	}
	summary, err := handler.service.StatusSummary(c.Request.Context(), filter)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "could not load status summary"})
		return
	}
	c.JSON(http.StatusOK, gin.H{"data": summary})
}

func (handler *VisionHandler) MetricsSummary(c *gin.Context) {
	filter, ok := parsePeriodFilter(c)
	if !ok {
		return
	}
	summary, err := handler.service.MetricsSummary(c.Request.Context(), filter)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "could not load metrics summary"})
		return
	}
	c.JSON(http.StatusOK, gin.H{"data": summary})
}

func parsePeriodFilter(c *gin.Context) (services.PeriodFilter, bool) {
	var filter services.PeriodFilter
	fromValue := c.Query("from")
	toValue := c.Query("to")

	if fromValue != "" {
		from, err := parseDate(fromValue)
		if err != nil {
			c.JSON(http.StatusBadRequest, gin.H{"error": "invalid from date", "details": map[string]string{"from": "use YYYY-MM-DD"}})
			return filter, false
		}
		filter.From = &from
	}
	if toValue != "" {
		to, err := parseDate(toValue)
		if err != nil {
			c.JSON(http.StatusBadRequest, gin.H{"error": "invalid to date", "details": map[string]string{"to": "use YYYY-MM-DD"}})
			return filter, false
		}
		toExclusive := to.Add(24 * time.Hour)
		filter.To = &toExclusive
	}
	if filter.From != nil && filter.To != nil && filter.From.After(*filter.To) {
		c.JSON(http.StatusBadRequest, gin.H{"error": "invalid period", "details": map[string]string{"period": "from must be before to"}})
		return filter, false
	}
	return filter, true
}

func parseDate(value string) (time.Time, error) {
	parsed, err := time.Parse("2006-01-02", value)
	if err != nil {
		return time.Time{}, err
	}
	return time.Date(parsed.Year(), parsed.Month(), parsed.Day(), 0, 0, 0, 0, time.UTC), nil
}
