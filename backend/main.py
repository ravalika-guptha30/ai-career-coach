from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "project": "AI Career Coach",
        "status": "running"
    }