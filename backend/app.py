from __future__ import annotations

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from pipeline.generator import make_synthetic_rows
from pipeline.runner import analyze_csv_text, analyze_rows


app = FastAPI(title="Clean Room Quality Risk Showcase", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/synthetic")
def synthetic(rows: int = 30) -> dict:
    bounded_rows = min(max(rows, 1), 250)
    return analyze_rows(make_synthetic_rows(bounded_rows))


@app.post("/analyze")
async def analyze(file: UploadFile = File(...)) -> dict:
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV uploads are accepted.")

    content = await file.read()
    if len(content) > 1_000_000:
        raise HTTPException(status_code=413, detail="CSV file is too large for this demo.")

    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise HTTPException(status_code=400, detail="CSV must be UTF-8 encoded.") from exc

    result = analyze_csv_text(text)
    if not result["ok"]:
        raise HTTPException(status_code=400, detail=result["errors"])
    return result

