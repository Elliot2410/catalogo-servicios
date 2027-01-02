# Catálogo de servicios (mini-LeanIX)

Catálogo para registrar aplicaciones, responsables, ambientes y dependencias entre
aplicaciones.

Busca responder preguntas como:

> Si se cae esta aplicación, ¿cuáles se afectan?

## Estado

En construcción. Ya se pueden crear, consultar, editar y borrar aplicaciones, con los datos
guardados en PostgreSQL. Hay registro, login con JWT y permisos por rol. Todavía no está lista
para producción, así que la API solo debe usarse en local.

## Cómo levantarlo

Necesitas Docker con Compose y Python 3.11 o superior.

1. Copia las variables de entorno y cambia `POSTGRES_PASSWORD` y `SECRET_KEY` en `.env`. Puedes
   generar cada valor con `openssl rand -hex 32`:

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

| Método | Ruta | Qué hace | Quién puede |
|---|---|---|---|
| `GET` | `/health` | Indica si la API responde | Cualquiera |
| `POST` | `/users` | Registra un usuario con rol `viewer` | Cualquiera |
| `POST` | `/login` | Devuelve un token que dura 30 minutos | Cualquiera |
| `GET` | `/users/me` | Muestra el usuario de la sesión | Con sesión |
| `PATCH` | `/users/{id}/role` | Cambia el rol de otro usuario | `admin` |
| `GET` | `/applications` | Lista las aplicaciones | Con sesión |
| `GET` | `/applications/{id}` | Consulta una aplicación | Con sesión |
| `POST` | `/applications` | Crea una aplicación | `architect`, `admin` |
| `PATCH` | `/applications/{id}` | Cambia solo los campos enviados | `architect`, `admin` |
| `DELETE` | `/applications/{id}` | Borra una aplicación | `admin` |

### Primer administrador

El registro siempre crea usuarios `viewer`. Para tener el primer `admin`, registra un usuario,
abre la consola de PostgreSQL y cambia su rol:

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

```sql
UPDATE users SET role = 'admin' WHERE email = 'correo@example.com';
```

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
