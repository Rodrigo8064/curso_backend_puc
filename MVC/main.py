# Apenas conecta tudo e sobe o servidor

from fastapi import FastAPI
from controller import router

app = FastAPI(title="To-Do MVC")
app.include_router(router)
