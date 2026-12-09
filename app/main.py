from datetime import UTC, datetime

from fastapi import FastAPI

#create the FastAPI application

app= FastAPI(
    title= "Secure DevSecOps API",
    description= "A demonstration of a secure DevSecOps API built with FastAPI",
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
        "timestamp": datetime.now(UTC).isoformat()
    }

