from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from . import models
from .routers import products


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="API Repostería",
    description="Backend de nuestra tienda de repostería",
    version="1.0.0",
    lifespan=lifespan
)


# PERMITIR CONEXIÓN CON NEXT.JS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# RUTAS
app.include_router(products.router)


@app.get("/")
def home():
    return {
        "message": "API de Repostería funcionando correctamente"
    }