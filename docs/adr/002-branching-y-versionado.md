# ADR-002: Estrategia de ramas (GitHub Flow) y versionado automático (Release Please)

- **Estado:** Aceptado
- **Fecha:** 2026-12-13
- **Autor:** @seukod

## Contexto
Uno de los objetivos principales del Golden Path es estandarizar cómo entran los cambios al repositorio, evitar merges con código roto y automatizar el historial de versiones sin trabajo manual propenso a errores.

## Decisión
1. Usar **GitHub Flow**: `main` siempre está en estado desplegable; todo cambio entra mediante ramas cortas (`feat/...`, `fix/...`, `docs/...`) y **Pull Requests** protegidos por checks obligatorios de CI.
2. Adoptar **Conventional Commits** (`feat:`, `fix:`, `docs:`, `chore:`, `ci:`) en los commits / títulos de PR.
3. Usar **`release-please`** en GitHub Actions para abrir automáticamente un PR de release que actualiza la versión semántica (SemVer) y `CHANGELOG.md`.

## Alternativas consideradas
1. **GitFlow clásico (`develop`, `release/*`, `hotfix/*`):** Demasiado pesado para proyectos medianos y equipos pequeños; introduce merges largos y conflictos innecesarios.
2. **Versionado manual con tags `git tag`:** Fácil de olvidar y suele dejar `CHANGELOG.md` desactualizado.

## Consecuencias
- **Positivas:** Historial limpio y legible, releases reproducibles en 1 clic (haciendo merge del PR de release) y práctica directa de flujo moderno de ingeniería.
- **Negativas / Trade-offs:** Requiere disciplina al escribir mensajes de commit con prefijo convencional (ej. `feat: agregar endpoint de métricas`).
