# Guía de Contribución

¡Gracias por contribuir a `py-skeleton`! Este repositorio sigue un flujo de trabajo estandarizado (**GitHub Flow** + **Conventional Commits**).

## Flujo de trabajo paso a paso

1. **Crea o elige un Issue** en el repositorio describiendo el cambio.
2. **Crea una rama corta** desde `main`:
   ```bash
   git checkout -b feat/mi-mejora
   ```
3. **Instala dependencias y haz tus cambios:**
   ```bash
   uv sync
   ```
4. **Valida calidad y tests antes de hacer commit:**
   ```bash
   uv run ruff check .
   uv run ruff format --check .
   uv run mypy src
   uv run pytest -v --cov=src
   ```
5. **Usa Conventional Commits** en tus mensajes de commit:
   - `feat:` nueva funcionalidad (sube versión minor)
   - `fix:` corrección de bug (sube versión patch)
   - `docs:` documentación o ADRs
   - `ci:` cambios en workflows, Docker o tooling
   - `test:` pruebas automatizadas
   - `refactor:` mejoras internas sin cambiar comportamiento
6. **Abre un Pull Request** hacia `main`, vincula el Issue (`Closes #N`) y espera que todos los checks de CI (`Quality`, `Tests`, `Docker`, `CodeQL`) pasen en verde.

## Decisiones de arquitectura (ADRs)
Si tu cambio introduce una nueva librería, patrón o cambio estructural, documenta el *por qué* creando un nuevo archivo en `docs/adr/` a partir de `docs/adr/000-template.md`.
