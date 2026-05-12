# Architecture

This showcase is intentionally small and deterministic.

## Components

- `pipeline/`: pure Python functions for schema normalization, quality checks, feature calculation, scoring, and synthetic row generation.
- `backend/`: FastAPI endpoints for health checks, synthetic demo results, and CSV analysis.
- `frontend/`: React dashboard for upload, summary metrics, and row-level explanations.
- `tests/`: focused checks for schema behavior, quality flags, and scoring behavior.

## Data Flow

1. A CSV is uploaded to the API or synthetic rows are requested.
2. The API passes text or rows into the Python pipeline.
3. The pipeline trims text, parses numeric values, and validates required fields.
4. Quality checks assign `quality_flag` and `issue_type`.
5. A deterministic synthetic score is computed from relative deviation, segment-level pressure, and quality status.
6. The API returns summary metrics and row-level explanations.
7. The dashboard renders the result without persisting input data.

## Design Limits

- No trained models.
- No real data.
- No database or durable upload directory.
- No industry-specific terminology.
- No background job queue.
- No binary artifacts.

## Scoring Explainability

The risk score is a transparent synthetic value in the range `0..100`. It is not a prediction and should not be treated as production decision support. The row output keeps `deviation`, `quality_flag`, and `issue_type` visible so a reviewer can see why a row was scored higher or lower.

