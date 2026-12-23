# Catálogo de servicios (mini-LeanIX)

Catálogo para registrar aplicaciones, responsables, ambientes y dependencias entre
aplicaciones.

Busca responder preguntas como:

> Si se cae esta aplicación, ¿cuáles se afectan?

## Estado

En construcción. Por ahora solo está la estructura inicial del proyecto.

## Stack

Es el stack planeado; se irá incorporando por etapas.

| Parte | Tecnologías |
|---|---|
| Backend | Python, FastAPI, SQLAlchemy, Pydantic, Alembic |
| Base de datos | PostgreSQL |
| Frontend | React con Vite |
| Infraestructura | Docker, GitHub Actions, AWS, Terraform |

## Estructura

```text
backend/   API
docs/      Decisiones de arquitectura y diagramas
infra/     Infraestructura como código
```
