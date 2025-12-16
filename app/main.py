from fastapi import FastAPI
from app.models import init_db 
from app.config import settings 

app = FastAPI() 

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/health/live")
def health_live():
    return {"status":"alive"}

@app.get("/health/ready")
def health_ready():
    try:
        init_db()

        return {"status":"ready"}
    except Exception:
        return {"status":"not ready"}