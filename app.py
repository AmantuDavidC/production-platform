from datetime import datetime, timezone

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Production platform is running"}

@app.get("/health")
def health():
    return {"status": "healthy", "timestamp": datetime.now(timezone.utc).isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
