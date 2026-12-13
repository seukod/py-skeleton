"""Aplicación FastAPI mínima de ejemplo para el Golden Path.

Reemplaza o amplía este módulo con el dominio de tu proyecto.
Sigue principios 12-Factor: toda configuración proviene de variables de entorno.
"""

import os
from dataclasses import dataclass

from fastapi import FastAPI

from app import __version__


@dataclass(frozen=True)
class Settings:
    """Configuración inmutable cargada desde variables de entorno."""

    service_name: str
    environment: str


def get_settings() -> Settings:
    """Lee las variables de entorno en tiempo de ejecución (facilita testing)."""
    return Settings(
        service_name=os.getenv("SERVICE_NAME", "py-skeleton"),
        environment=os.getenv("APP_ENV", "development"),
    )


app = FastAPI(
    title=get_settings().service_name,
    version=__version__,
    description="Servicio base del repositorio plantilla Golden Path.",
)


@app.get("/health", tags=["observability"])
def health() -> dict[str, str]:
    """Endpoint de salud (usado por Docker HEALTHCHECK y balanceadores)."""
    return {"status": "ok"}


@app.get("/version", tags=["metadata"])
def version() -> dict[str, str]:
    """Devuelve metadatos básicos de despliegue del servicio."""
    settings = get_settings()
    return {
        "service": settings.service_name,
        "version": __version__,
        "environment": settings.environment,
    }
