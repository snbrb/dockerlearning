from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from Docker but updated now oka"}

@app.get("/health")
def health():
    return {"status": "healthy"}