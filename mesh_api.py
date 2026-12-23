
from fastapi import FastAPI, HTTPException
from mesh_security import check_security_config

app = FastAPI(title="MESH MASTER API")


@app.on_event("startup")
async def startup_security_check():
    check_security_config()


@app.get("/")
async def home():
    return {"status": "MESH MASTER API ready"}


@app.post("/api/diary")
async def diary():
    raise HTTPException(
        status_code=410,
        detail="Diary API is temporarily disabled"
    )


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "service": "MESH MASTER API"
    }
