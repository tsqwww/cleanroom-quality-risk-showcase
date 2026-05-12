# Clean Room Quality Risk Showcase

A public demo for CSV/table normalization, data quality checks, synthetic risk scoring, and an explainable dashboard.

The project uses a deliberately neutral subject area:

- `batch`
- `item`
- `segment`
- `planned_value`
- `observed_value`
- `deviation`
- `risk_score`
- `quality_flag`
- `issue_type`

No real operational data, industry language, trained models, private configs, or copied project assets are included.

## What It Does

1. Generates synthetic table rows in memory.
2. Normalizes uploaded CSV values into a stable schema.
3. Applies deterministic quality checks.
4. Computes transparent synthetic risk scores.
5. Serves results through a FastAPI backend.
6. Displays summary and row-level explanations in a React dashboard.

## Quick Start

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -r requirements-dev.txt
pytest
uvicorn backend.app:app --reload
```

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend expects the API at `http://127.0.0.1:8000` by default.

## Repository Checks

Run the Python checks before opening a pull request or publishing the first commit:

```bash
python -m pytest
```

Run the frontend checks from the `frontend/` directory:

```bash
npm install
npm run build
```

GitHub Actions runs both checks on pushes and pull requests to `main`.

## CSV Input Schema

Required columns:

```text
batch,item,segment,planned_value,observed_value
```

The backend returns normalized rows with:

```text
deviation,risk_score,quality_flag,issue_type
```

## Synthetic Data

Generate example CSV to stdout:

```bash
python -m pipeline.generator --rows 20
```

This command creates synthetic demo records only. Do not commit generated CSV files.

## Privacy Statement

This repository is designed as a clean-room public showcase. It contains no real data, no private uploads, no result exports, no trained models, no database files, and no binary datasets. Uploaded CSV content is processed in memory by the demo API and is not written to disk by the application code.

If you adapt this project, keep private data out of version control, review `.gitignore`, and run the safety checks listed below before publishing.

## Safety Checks Before Publishing

```bash
rg -n -i "forbidden|private|secret|password|token|credential|industry|customer|client|real data" .
gitleaks detect --source . --no-banner
Get-ChildItem -Recurse -File | Where-Object { $_.Length -gt 5MB } | Select-Object FullName,Length
Get-ChildItem -Force -Filter ".env*" | Select-Object Name,Length
git diff --stat
git diff
```

Also manually confirm that no CSV, XLSX, Parquet, database, model, upload, result, or log artifacts are staged.

## Publishing To GitHub

1. Create an empty GitHub repository.
2. Review the local status:

   ```bash
   git status --short
   ```

3. Stage the intended public files:

   ```bash
   git add .github .gitattributes .gitignore .env.example LICENSE README.md pyproject.toml requirements.txt requirements-dev.txt backend docs frontend pipeline tests
   ```

4. Commit:

   ```bash
   git commit -m "Initial clean-room quality risk showcase"
   ```

5. Connect the remote and push:

   ```bash
   git remote add origin https://github.com/<your-user>/<your-repo>.git
   git push -u origin main
   ```

6. Open the repository on GitHub and confirm the CI workflow passes.

## License

MIT
