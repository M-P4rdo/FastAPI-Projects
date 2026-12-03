# 📦 Product Management API

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

API REST asíncrona para gestionar un catálogo de productos (CRUD), construida con **FastAPI**, **MongoDB** y el driver asíncrono **Motor**.

[🇬🇧 English version](#-english-version)

## 🧱 Arquitectura

```mermaid
flowchart LR
    C[Cliente / Swagger UI] -->|HTTP JSON| R[Router /products]
    R -->|valida con Pydantic| S[schemas.py]
    R --> CR[crud.py]
    CR -->|Motor async| DB[(MongoDB<br/>products)]
```

| Capa | Archivo | Responsabilidad |
|---|---|---|
| Entrada | `app/main.py` | Crea la app FastAPI y registra los routers |
| Rutas | `app/routers/products.py` | Endpoints HTTP y códigos de respuesta |
| Validación | `app/schemas.py` | Modelo `ProductSchema` (Pydantic v2) |
| Datos | `app/crud.py` | Operaciones sobre MongoDB y serialización de `ObjectId` |
| Conexión | `app/database.py` | Cliente Motor configurado desde `.env` |

## 🔌 Endpoints

| Método | Ruta | Descripción | Respuesta |
|---|---|---|---|
| `POST` | `/products/` | Crea un producto | `201` |
| `GET` | `/products/` | Lista productos (máx. 100) | `200` |
| `GET` | `/products/{id}` | Obtiene un producto | `200` / `404` |
| `PUT` | `/products/{id}` | Actualiza un producto | `200` / `404` |
| `DELETE` | `/products/{id}` | Elimina un producto | `200` / `404` |

Ejemplo de cuerpo:

```json
{ "name": "Teclado mecánico", "price": 79.99, "category": "Accessories", "description": "RGB, switches rojos" }
```

## ▶️ Cómo ejecutarlo

### Opción A: Docker (recomendada)
Desde la raíz del repositorio:
```bash
docker compose up --build products-api
```
Documentación interactiva: http://localhost:8001/docs

### Opción B: local
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env          # Linux/macOS: cp .env.example .env
python seed.py                  # opcional: carga productos de ejemplo
uvicorn app.main:app --reload
```
Requiere MongoDB corriendo en `localhost:27017`. Documentación: http://127.0.0.1:8000/docs

---

## 🇬🇧 English version

Asynchronous REST API for managing a product catalog (CRUD), built with **FastAPI**, **MongoDB** and the async **Motor** driver.

- **Endpoints:** `POST /products/` (201), `GET /products/`, `GET|PUT|DELETE /products/{id}` (404 when the product does not exist or the id is invalid).
- **Run with Docker:** `docker compose up --build products-api` from the repository root, then open http://localhost:8001/docs.
- **Run locally:** create a virtualenv, `pip install -r requirements.txt`, copy `.env.example` to `.env`, optionally `python seed.py`, then `uvicorn app.main:app --reload`.
