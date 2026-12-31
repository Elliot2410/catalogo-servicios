from fastapi import FastAPI

from .routers import applications, users

app = FastAPI(title="Catálogo de servicios")

app.include_router(applications.router)
app.include_router(users.router)

@app.get("/health")
def health():
    return {"status": "ok"}
