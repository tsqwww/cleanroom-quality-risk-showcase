# Safety Checklist

Run these checks before publishing the repository.

## Forbidden Words

Keep project-specific forbidden terms outside this repository, then pass them as a shell variable:

```powershell
$env:FORBIDDEN_PATTERN = "term_one|term_two|term_three"
rg -n -i $env:FORBIDDEN_PATTERN .
```

Also check for non-English text if the public demo must stay fully neutral:

```powershell
rg -n -P "\p{Cyrillic}" .
```

## Secrets

```powershell
gitleaks detect --source . --no-banner
```

## Large Binary Files

```powershell
Get-ChildItem -Recurse -File |
  Where-Object { $_.Length -gt 5MB } |
  Select-Object FullName,Length
```

## Environment Files

```powershell
Get-ChildItem -Force -Filter ".env*" | Select-Object Name,Length
```

Only `.env.example` should be committed.

## Manual Diff Review

```powershell
git status --short
git diff --stat
git diff
```

Confirm that no generated data, uploads, results, logs, spreadsheets, databases, parquet files, serialized models, or private configuration files are staged.
