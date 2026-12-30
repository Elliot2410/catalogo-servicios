# Catálogo de servicios (mini-LeanIX)

Catálogo para registrar aplicaciones, responsables, ambientes y dependencias entre
aplicaciones.

Busca responder preguntas como:

> Si se cae esta aplicación, ¿cuáles se afectan?

## Estado

En construcción. Ya se pueden crear, consultar, editar y borrar aplicaciones, con los datos
guardados en PostgreSQL. Todavía no hay autenticación, así que la API solo debe usarse en local.

## Cómo levantarlo

Necesitas Docker con Compose y Python 3.11 o superior.

1. Copia las variables de entorno y cambia la contraseña en `.env`:

   ```bash
   cp .env.example .env
   ```

2. Inicia PostgreSQL. Queda disponible en el puerto 5433:

   ```bash
   docker compose up -d
   ```

3. Instala las dependencias, crea las tablas e inicia la API:

   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   alembic upgrade head
   fastapi dev app/main.py
   ```

La documentación interactiva queda en http://127.0.0.1:8000/docs.

## API

| Método | Ruta | Qué hace |
|---|---|---|
| `GET` | `/health` | Indica si la API responde |
| `POST` | `/applications` | Crea una aplicación |
| `GET` | `/applications` | Lista las aplicaciones |
| `GET` | `/applications/{id}` | Consulta una aplicación |
| `PATCH` | `/applications/{id}` | Cambia solo los campos enviados |
| `DELETE` | `/applications/{id}` | Borra una aplicación |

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
backend/       API y migraciones
docs/          Decisiones de arquitectura y diagramas
infra/         Infraestructura como código
compose.yaml   PostgreSQL para desarrollo
```
