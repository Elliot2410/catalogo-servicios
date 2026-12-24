from fastapi import FastAPI


app = FastAPI(title = "Catálogo de servicios")

@app.get("/health")
def health():
    return {"status": "ok"}