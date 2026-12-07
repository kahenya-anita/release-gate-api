# release-gate-api

A small Django API that reports the public status of blog posts.

## What it does

- `GET /health` returns the service status.
- `GET /posts/<id>/status` returns the public status of a post, mapped from its review state.

The mapping rules are in `docs/api-contract.md`.

## Layout

| Path | Purpose |
|---|---|
| `posts/` | Status map and the status endpoint |
| `feeds/` | Legacy feed ping helper |
| `tests/` | API, status map and legacy feed tests |
| `scripts/smoke.py` | Starts the API and checks the smoke paths |
| `.github/workflows/release.yml` | Release workflow |
| `docs/` | API contract and release gate |

## Run it locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python scripts/smoke.py
```

## Releases

A release branch is checked by the `release` workflow in GitHub Actions. The rules for shipping are in `docs/release-gate.md`.
