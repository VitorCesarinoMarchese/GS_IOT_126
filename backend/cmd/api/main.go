package main

import (
	"log"
	"os"

	"github.com/gin-gonic/gin"

	"lunar-dust-detector/backend/internal/database"
	"lunar-dust-detector/backend/internal/routes"
)

func main() {
	dbPath := envOrDefault("LUNARFIRE_DB_PATH", envOrDefault("LUNARDUST_DB_PATH", "lunar_fire.db"))
	port := envOrDefault("PORT", "8080")
	migrationsDir := envOrDefault("MIGRATIONS_DIR", database.MigrationsDir())
	snapshotsDir := os.Getenv("SNAPSHOTS_DIR")

	db, err := database.Open(database.DSNFromPath(dbPath))
	if err != nil {
		log.Fatalf("open database: %v", err)
	}
	defer db.Close()

	if err := database.Migrate(db, migrationsDir); err != nil {
		log.Fatalf("run migrations: %v", err)
	}

	gin.SetMode(envOrDefault("GIN_MODE", gin.ReleaseMode))
	router := routes.NewRouterWithOptions(db, routes.Options{SnapshotsDir: snapshotsDir})

	log.Printf("LunarFire Watch backend listening on :%s", port)
	if err := router.Run(":" + port); err != nil {
		log.Fatalf("run server: %v", err)
	}
}

func envOrDefault(key, fallback string) string {
	value := os.Getenv(key)
	if value == "" {
		return fallback
	}
	return value
}
