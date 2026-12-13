## ¿Qué cambia este Pull Request?
<!-- Describe de forma clara y breve el cambio realizado -->

## Issue relacionado
<!-- Usa "Closes #N" para cerrar automáticamente el issue al hacer merge -->
Closes #

## Tipo de cambio
- [ ] `feat:` Nueva funcionalidad
- [ ] `fix:` Corrección de error
- [ ] `docs:` Documentación o ADRs
- [ ] `ci:` Cambios en GitHub Actions / Docker / tooling
- [ ] `refactor:` Refactorización sin cambio de comportamiento

## ¿Cómo se probó?
- [ ] `uv run ruff check .` y `uv run ruff format --check .`
- [ ] `uv run mypy src`
- [ ] `uv run pytest -v --cov=src`
- [ ] Probado manualmente (ej. `curl` / `/docs` / `docker compose`)

## Checklist de ingeniería
- [ ] El cambio es pequeño y enfocado en un solo objetivo
- [ ] Se actualizaron los tests y/o documentación correspondiente
- [ ] Si hay una decisión arquitectónica relevante, se agregó o actualizó un ADR en `docs/adr/`
- [ ] No se incluyeron secretos, tokens ni archivos `.env`
