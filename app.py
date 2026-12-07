from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Production platform is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}
