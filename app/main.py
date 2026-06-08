from fastapi import FastAPI
from app.config.database import db

app = FastAPI();

@app.get("/")

def home():
    return {"success": True, "message": "server started"}
