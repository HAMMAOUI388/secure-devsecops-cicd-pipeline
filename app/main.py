from fastapi import FastAPI
from datetime import datetime, timezone

#create the FastAPI application

app= FastAPI(
    title= "secure DevSecOps API",
    description= "a demonstration of a secure DevSecOps API built with FastAPI",
    version= "1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "welcome to the secure devsecops plateform",
        "status": "running"
    }
@app.get("/health")
def health_check():
    return{
        "status":"healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

