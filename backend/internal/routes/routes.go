package routes

import (
	"database/sql"
	"net/http"

	"github.com/gin-gonic/gin"

	"lunar-dust-detector/backend/internal/handlers"
	"lunar-dust-detector/backend/internal/services"
)

type Options struct {
	SnapshotsDir string
}

func NewRouter(db *sql.DB) *gin.Engine {
	return NewRouterWithOptions(db, Options{})
}

func NewRouterWithOptions(db *sql.DB, options Options) *gin.Engine {
	router := gin.New()
	router.Use(gin.Recovery())
	router.Use(corsMiddleware())

	detectionService := services.NewDetectionService(db)
	visionHandler := handlers.NewVisionHandler(detectionService)

	api := router.Group("/api/vision")
	api.POST("/detections", visionHandler.CreateDetection)
	api.GET("/detections/latest", visionHandler.LatestDetection)
	api.GET("/detections", visionHandler.ListDetections)
	api.GET("/risk-summary", visionHandler.RiskSummary)
	api.GET("/status-summary", visionHandler.StatusSummary)
	api.GET("/metrics-summary", visionHandler.MetricsSummary)

	if options.SnapshotsDir != "" {
		router.Static("/snapshots", options.SnapshotsDir)
	}

	return router
}

func corsMiddleware() gin.HandlerFunc {
	return func(c *gin.Context) {
		c.Header("Access-Control-Allow-Origin", "*")
		c.Header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
		c.Header("Access-Control-Allow-Headers", "Content-Type, Authorization")
		if c.Request.Method == http.MethodOptions {
			c.AbortWithStatus(http.StatusNoContent)
			return
		}
		c.Next()
	}
}
