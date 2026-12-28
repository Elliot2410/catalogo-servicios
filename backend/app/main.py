from fastapi import FastAPI
from .routers import applications

app = FastAPI(title = "Catálogo de servicios")

app.include_router(applications.router)

@app.get("/health")
def health():
    return {"status": "ok"}