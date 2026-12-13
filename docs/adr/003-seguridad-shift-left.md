# ADR-003: Seguridad Shift-Left integrada en el flujo de desarrollo

- **Estado:** Aceptado
- **Fecha:** 2026-12-13
- **Autor:** @seukod

## Contexto
Detectar vulnerabilidades, dependencias desactualizadas o secretos filtrados cuando el sistema ya está en producción es costoso y riesgoso. Queremos mover los controles de seguridad hacia el inicio del ciclo de desarrollo (*Shift-Left*).

## Decisión
Incorporar 5 controles complementarios desde el inicio:
1. **CodeQL** en GitHub Actions para análisis estático (SAST) de código Python en cada PR y semanalmente.
2. **Dependabot** para monitorear vulnerabilidades y abrir PRs de actualización en Python, Docker y GitHub Actions.
3. **Secret Scanning + Push Protection** habilitados en la configuración del repositorio en GitHub.
4. **Contenedor Docker endurecido:** build *multi-stage* y ejecución con usuario sin privilegios (`appuser`, no `root`).
5. **`SECURITY.md`** definiendo el canal responsable para reportar vulnerabilidades.

## Alternativas consideradas
1. **Revisiones manuales esporádicas:** No escalan y dependen de la memoria humana.
2. **Herramientas SaaS de pago (Snyk/SonarCloud pagos):** Innecesarias cuando GitHub ofrece CodeQL, Dependabot y Secret Scanning de forma nativa y gratuita para repositorios públicos.

## Consecuencias
- **Positivas:** Cobertura real de seguridad con costo cero y visibilidad centralizada en la pestaña *Security* de GitHub.
- **Negativas / Trade-offs:** Dependabot genera PRs periódicos que deben revisarse y mergearse para no acumular alertas.
