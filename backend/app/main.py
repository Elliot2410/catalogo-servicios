from fastapi import FastAPI


app = FastAPI()
FastAPI(title="Catálogo de servicios")
@app.get("/health")
def health():
    return {"status": "ok"}