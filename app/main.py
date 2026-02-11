from fastapi import FastAPI

app = FastAPI(title="Movie Booking API")

@app.get("/health")
async def health():
    return {"status": "ok"}
