# Esquema do Banco de Dados

Migration do Goose: `backend/migrations/00001_create_hazard_detections.sql`

Tabela: `hazard_detections`

| Campo | Tipo | Observações |
| --- | --- | --- |
| id | integer | chave primária autoincremento |
| device_id | text | obrigatório |
| hazard_status | text | obrigatório, validado pelo backend |
| risk_level | text | obrigatório, validado pelo backend |
| confidence | real | confiança retornada pelo Roboflow |
| brightness | real | obrigatório |
| contrast | real | obrigatório |
| blur_score | real | opcional |
| smoke_score | real | obrigatório |
| fire_score | real | obrigatório |
| red_orange_ratio | real | opcional |
| edge_density | real | opcional |
| frame_source | text | obrigatório |
| model_provider | text | `roboflow` ou `opencv-fallback` |
| image_path | text | caminho opcional do snapshot de alto risco |
| created_at | datetime | padrão `current_timestamp`; o valor `capturedAt` do payload é armazenado neste campo |
