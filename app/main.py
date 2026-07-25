from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI(title="Nginx Proxy Test")

# Монтируем папку static
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI! Запрос успешно прошел через Nginx."}

@app.get("/health")
def health_check():
    return {"status": "ok", "server": "FastAPI (Uvicorn)"}