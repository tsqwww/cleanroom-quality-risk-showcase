# Privacy Review

## Scope

This review covers the public demo repository only. The project is a clean-room implementation using neutral table fields and synthetic examples generated at runtime.

## Included

- Source code for a deterministic demo pipeline.
- FastAPI service code.
- React dashboard source.
- Tests and documentation.
- Environment variable template without secrets.

## Excluded

- Real datasets.
- Uploaded files.
- Result exports.
- Logs.
- Spreadsheets.
- Database files.
- Parquet files.
- Serialized models.
- Trained models.
- Private prompts or configs.

## Runtime Handling

The API reads uploaded CSV content into memory, analyzes it, and returns the result. The application code does not create a durable upload folder or write analyzed rows to disk.

## Publication Checklist

- Run forbidden-word and secret scans.
- Check for large binaries.
- Check `.env` handling.
- Review `git diff`.
- Confirm generated data files are not staged.

