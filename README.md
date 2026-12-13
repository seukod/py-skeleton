# `py-skeleton` — Golden Path Python

[![CI](https://github.com/seukod/py-skeleton/actions/workflows/ci.yml/badge.svg)](https://github.com/seukod/py-skeleton/actions/workflows/ci.yml)
[![CodeQL](https://github.com/seukod/py-skeleton/actions/workflows/codeql.yml/badge.svg)](https://github.com/seukod/py-skeleton/actions/workflows/codeql.yml)
[![Pages](https://github.com/seukod/py-skeleton/actions/workflows/pages.yml/badge.svg)](https://seukod.github.io/py-skeleton/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Repositorio plantilla (**Golden Path**) de ingeniería de software en **Python 3.12** diseñado para iniciar proyectos nuevos con estándar profesional desde el minuto 0: calidad automatizada, seguridad *Shift-Left*, entorno reproducible, gobernanza de GitHub y documentación de decisiones arquitectónicas (**ADRs**).

---

## Arquitectura del Flujo de Ingeniería (C4 — Nivel Contexto y Contenedores)

```mermaid
flowchart LR
    Dev["Desarrollador (@seukod)<br/>Local / Codespaces"] -->|GitHub Flow + PR| GH["GitHub Repository<br/>(Branch Protection + CODEOWNERS)"]
    GH -->|Pull Request / Push| CI["GitHub Actions: CI<br/>Ruff · Mypy · Pytest · Docker Smoke Test"]
    GH -->|SAST| CodeQL["GitHub Actions: CodeQL<br/>Análisis estático de seguridad"]
    GH -->|Dependencias| Dep["Dependabot<br/>uv · Docker · Actions"]
    GH -->|Merge a main| Rel["Release Please<br/>SemVer + CHANGELOG automático"]
    GH -->|docs/| Pages["GitHub Pages<br/>Documentación pública"]
```

---

## Qué incluye esta plantilla

| Área | Implementación | Archivos clave |
|---|---|---|
| **Aplicación base** | FastAPI mínima (12-Factor, `/health`, `/version`, OpenAPI en `/docs`) | `src/app/main.py`, `tests/test_health.py` |
| **Calidad de código** | `uv` + `uv.lock`, `ruff` (lint + formato), `mypy --strict`, `pytest` (100% cobertura) | `pyproject.toml`, `.python-version` |
| **Entorno reproducible** | Docker *multi-stage* con usuario no-root (`appuser`) + DevContainer para Codespaces | `Dockerfile`, `docker-compose.yml`, `.devcontainer/` |
| **CI/CD y Releases** | Checks obligatorios en PR, smoke test Docker, SemVer y `CHANGELOG.md` automáticos | `.github/workflows/ci.yml`, `release-please.yml` |
| **Seguridad Shift-Left** | CodeQL (Python), Dependabot (uv/Docker/Actions), política de seguridad | `.github/workflows/codeql.yml`, `dependabot.yml`, `SECURITY.md` |
| **Gobernanza y Docs** | `CODEOWNERS`, plantillas YAML de Issues, checklist de PR, `SPEC.md`, ADRs y Pages | `.github/`, `SPEC.md`, `docs/adr/`, `docs/index.html` |

---

## Cómo usar esta plantilla

1. Haz clic en **`Use this template`** → **`Create a new repository`** en GitHub.
2. Clona tu nuevo repositorio (o ábrelo directamente en **GitHub Codespaces**).
3. Instala y verifica todo en local:

```bash
# Instalar dependencias exactas desde uv.lock
uv sync

# Ejecutar toda la suite de calidad y pruebas
uv run ruff check .
uv run ruff format --check .
uv run mypy src
uv run pytest -v --cov=src

# Levantar el servidor local (OpenAPI interactivo en http://127.0.0.1:8000/docs)
uv run uvicorn app.main:app --reload
```

### Levantar con Docker

```bash
docker compose up --build
```

---

## Documentación de Ingeniería

- **Especificación del proyecto:** [SPEC.md](SPEC.md)
- **Decisiones de Arquitectura (ADRs):**
  - [ADR-000: Plantilla de ADR](docs/adr/000-template.md)
  - [ADR-001: Stack Python 3.12 + uv + ruff + mypy + FastAPI](docs/adr/001-stack-python-uv-ruff.md)
  - [ADR-002: GitHub Flow y versionado automático con Release Please](docs/adr/002-branching-y-versionado.md)
  - [ADR-003: Seguridad Shift-Left integrada](docs/adr/003-seguridad-shift-left.md)
- **Cómo contribuir:** [CONTRIBUTING.md](CONTRIBUTING.md)
- **Política de seguridad:** [SECURITY.md](SECURITY.md)
