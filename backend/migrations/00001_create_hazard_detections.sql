-- +goose Up
CREATE TABLE IF NOT EXISTS hazard_detections (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    hazard_status TEXT NOT NULL,
    risk_level TEXT NOT NULL,
    confidence REAL,
    brightness REAL NOT NULL,
    contrast REAL NOT NULL,
    blur_score REAL,
    smoke_score REAL NOT NULL,
    fire_score REAL NOT NULL,
    red_orange_ratio REAL,
    edge_density REAL,
    frame_source TEXT NOT NULL,
    model_provider TEXT NOT NULL,
    image_path TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_hazard_detections_created_at
    ON hazard_detections(created_at);

CREATE INDEX IF NOT EXISTS idx_hazard_detections_risk_level
    ON hazard_detections(risk_level);

CREATE INDEX IF NOT EXISTS idx_hazard_detections_hazard_status
    ON hazard_detections(hazard_status);

-- +goose Down
DROP TABLE IF EXISTS hazard_detections;
