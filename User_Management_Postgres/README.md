# 👤 User Management API

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-000000?style=flat-square&logo=jsonwebtokens&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

API REST de gestión de usuarios con **autenticación JWT**, contraseñas cifradas con **bcrypt**, **PostgreSQL** mediante **SQLAlchemy** y migraciones versionadas con **Alembic**.

[🇬🇧 English version](#-english-version)

## 🧱 Arquitectura

```mermaid
flowchart LR
    C[Cliente] -->|POST /auth/login| A[Router auth]
    A -->|verifica bcrypt| DB[(PostgreSQL<br/>users)]
    A -->|JWT| C
    C -->|Bearer token| U[Router users]
    U -->|get_current_user| J{¿Token válido?}
    J -->|no| E[401 Unauthorized]
    J -->|sí| CR[crud.py] --> DB
    M[Alembic migrations] -.->|esquema| DB
```

| Capa | Archivo | Responsabilidad |
|---|---|---|
| Entrada | `app/main.py` | App FastAPI y routers |
| Rutas | `app/routers/auth.py`, `app/routers/users.py` | Login y CRUD de usuarios |
| Seguridad | `app/auth.py` | Hash/verificación de contraseñas, emisión y validación de JWT |
| Modelos | `app/models.py` / `app/schemas.py` | Tabla `users` (SQLAlchemy) y contratos de entrada/salida (Pydantic) |
| Migraciones | `migrations/` | Esquema versionado; la URL se lee de `DATABASE_URL` |

## 🔌 Endpoints

| Método | Ruta | Auth | Descripción |
|---|---|---|---|
| `POST` | `/auth/login` | — | Devuelve un token JWT (`{ "email", "password" }`) |
| `POST` | `/users/` | — | Registra un usuario |
| `GET` | `/users/?skip=0&limit=10` | 🔒 | Lista usuarios paginados |
| `GET` | `/users/{user_id}` | 🔒 | Obtiene un usuario |
| `PUT` | `/users/{username}` | 🔒 | Actualiza un usuario |
| `DELETE` | `/users/{user_id}` | 🔒 | Elimina un usuario |

🔒 = requiere el encabezado `Authorization: Bearer <token>`.

## ▶️ Cómo ejecutarlo

### Opción A: Docker (recomendada)
Desde la raíz del repositorio:
```bash
docker compose up --build users-api
```
Las migraciones se aplican solas al arrancar. Documentación: http://localhost:8002/docs

### Opción B: local
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env          # completa DATABASE_URL y SECRET_KEY
alembic upgrade head            # crea la tabla users
python seed.py                  # opcional: usuarios de ejemplo
uvicorn app.main:app --reload
```

### Flujo rápido en Swagger
1. `POST /users/` para crear un usuario.
2. `POST /auth/login` y copiar el `access_token`.
3. Botón **Authorize** → pegar el token → probar los endpoints 🔒.

---

## 🇬🇧 English version

User management REST API with **JWT authentication**, **bcrypt**-hashed passwords, **PostgreSQL** via **SQLAlchemy** and versioned **Alembic** migrations.

- **Endpoints:** `POST /auth/login`, `POST /users/` (public); `GET /users/`, `GET|DELETE /users/{user_id}`, `PUT /users/{username}` (require `Authorization: Bearer <token>`).
- **Run with Docker:** `docker compose up --build users-api` from the repository root; migrations run on startup. Docs at http://localhost:8002/docs.
- **Run locally:** create a virtualenv, `pip install -r requirements.txt`, copy `.env.example` to `.env`, run `alembic upgrade head`, optionally `python seed.py`, then `uvicorn app.main:app --reload`.
