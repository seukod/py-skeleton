# ADR-001: Elección del stack Python con `uv`, `ruff`, `mypy` y `FastAPI`

- **Estado:** Aceptado
- **Fecha:** 2026-12-13
- **Autor:** @seukod

## Contexto
Necesitamos un stack base para la plantilla Golden Path que sea rápido de configurar, fácil de leer para estudiantes y equipos modernos, y que ofrezca feedback inmediato sobre errores de estilo, tipado y pruebas.

## Decisión
Adoptar **Python 3.12** junto con:
- **`uv`** para gestión de entornos virtuales y dependencias con lockfile (`uv.lock`).
- **`ruff`** como linter y formateador unificado.
- **`mypy`** para verificación estática de tipos.
- **`pytest` + `httpx`** para pruebas automatizadas.
- **`FastAPI` + `uvicorn`** como servicio HTTP mínimo con contrato OpenAPI autogenerado.

## Alternativas consideradas
1. **`pip` + `venv` + `flake8` + `black` + `isort`:** Funciona, pero requiere mantener 4 herramientas separadas, es más lento en CI y no genera un lockfile determinista por defecto.
2. **Poetry:** Excelente herramienta, pero notablemente más lenta que `uv` en resolución de dependencias y ejecución en GitHub Actions.
3. **Flask:** Más minimalista, pero no ofrece validación por tipos ni generación automática de esquema OpenAPI como FastAPI.

## Consecuencias
- **Positivas:** CI muy rápido, un solo archivo de configuración (`pyproject.toml`), lockfile determinista y curva de aprendizaje limpia.
- **Negativas / Trade-offs:** Quien clone el repo debe instalar `uv` (aunque se mitiga con el `DevContainer` y `Dockerfile`, que ya lo traen preinstalado).
