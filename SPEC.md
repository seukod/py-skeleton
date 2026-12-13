# SPEC — `py-skeleton` (Golden Path Python)

## 1. Problema
Al iniciar un proyecto nuevo de software, es común perder horas configurando manualmente linter, pruebas, Docker, seguridad y CI/CD — o peor aún, omitirlos y acumular deuda técnica desde el primer commit.

## 2. Objetivo
Proveer un **repositorio plantilla ("Golden Path")** listo para reutilizar mediante **`Use this template`** en GitHub, que incorpore desde el día 1:
- Estructura limpia de código y pruebas (`src/` + `tests/`).
- Documentación de ingeniería (`SPEC.md`, ADRs y diagrama C4).
- Entorno reproducible local y en la nube (`Docker`, `docker-compose`, `DevContainer` para VS Code / GitHub Codespaces).
- Automatización completa de calidad, seguridad y versiones (`GitHub Actions`, `CodeQL`, `Dependabot`, `Release Please`, `GitHub Pages`).

## 3. Requisitos Funcionales (API de ejemplo mínima)
La aplicación incluida es intencionalmente pequeña para que puedas reemplazarla rápidamente por el dominio de cualquier proyecto real:
- `GET /health` → responde HTTP `200` con `{"status": "ok"}`.
- `GET /version` → responde HTTP `200` con `{"service": "<SERVICE_NAME>", "version": "<APP_VERSION>", "environment": "<APP_ENV>"}`.
- Documentación OpenAPI automática en `/docs`.

## 4. Requisitos No Funcionales
- **Reproducibilidad:** cualquier desarrollador debe poder instalar y correr tests con `uv sync && uv run pytest` o levantar el servicio con `docker compose up --build`.
- **Seguridad por defecto (Shift-Left):** contenedor Docker ejecutando como usuario sin privilegios (`appuser`), escaneo estático con CodeQL, dependencias monitoreadas por Dependabot y sin secretos hardcodeados (12-Factor App).
- **Feedback rápido:** el pipeline de CI (`quality` + `test` + `docker`) debe ejecutarse en menos de 2 minutos.
- **Trazabilidad:** toda decisión arquitectónica importante debe registrarse como un ADR en `docs/adr/`.

## 5. Fuera de Alcance (Non-Goals)
- Persistencia en base de datos (cada proyecto derivado elegirá su BD según necesidad y lo documentará en un ADR).
- Autenticación de usuarios o lógica de negocio compleja.
- Infraestructura cloud específica (Terraform/AWS/Azure), reservada para proyectos derivados.
