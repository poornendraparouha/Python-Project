from fastapi import FastAPI

app = FastAPI();

@app.get("/")

def home():
    return {"success": True, "message": "server started"}
    
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }