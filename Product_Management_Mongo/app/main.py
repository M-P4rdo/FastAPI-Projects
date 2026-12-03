from fastapi import FastAPI
from app.routers import products

app = FastAPI(title="Product Management API")

app.include_router(products.router)