# Database Schema

Goose migration: `backend/migrations/00001_create_vision_detections.sql`

Table: `vision_detections`

| Field | Type | Notes |
| --- | --- | --- |
| id | integer | primary key autoincrement |
| device_id | text | required |
| visibility_status | text | required, validated by backend |
| risk_level | text | required, validated by backend |
| confidence | real | Roboflow confidence |
| brightness | real | required |
| contrast | real | required |
| blur_score | real | optional |
| dust_score | real | required |
| edge_density | real | optional |
| frame_source | text | required |
| model_provider | text | `roboflow` or `opencv-fallback` |
| image_path | text | optional high risk snapshot path |
| created_at | datetime | defaults to current timestamp; payload `capturedAt` is stored here |
