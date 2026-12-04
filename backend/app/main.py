from fastapi import FastAPI

app = FastAPI(
    title="AgriiQ API",
    description="South African Agricultural Intelligence Platform",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "name": "AgriiQ",
        "message": "Welcome to AgriiQ Agricultural Intelligence.",
        "status": "operational",
        "version": "0.1.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AgriiQ API"
    }