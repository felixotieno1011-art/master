from fastapi import FastAPI

app = FastAPI(title="Felpesa")

@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}
