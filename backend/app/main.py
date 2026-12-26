from fastapi import FastAPI

app = FastAPI(title="CivicLens API", version="0.1.0")


@app.get("/")
def read_root():
    return {"message": "Welcome to CivicLens API"}


@app.get("/api/health")
def health_check():
    return {"status": "ok"}