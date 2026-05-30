-- +goose Up
CREATE TABLE IF NOT EXISTS vision_detections (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    visibility_status TEXT NOT NULL,
    risk_level TEXT NOT NULL,
    confidence REAL,
    brightness REAL NOT NULL,
    contrast REAL NOT NULL,
    blur_score REAL,
    dust_score REAL NOT NULL,
    edge_density REAL,
    frame_source TEXT NOT NULL,
    model_provider TEXT NOT NULL,
    image_path TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_vision_detections_created_at
    ON vision_detections(created_at);

CREATE INDEX IF NOT EXISTS idx_vision_detections_risk_level
    ON vision_detections(risk_level);

CREATE INDEX IF NOT EXISTS idx_vision_detections_visibility_status
    ON vision_detections(visibility_status);

-- +goose Down
DROP TABLE IF EXISTS vision_detections;
