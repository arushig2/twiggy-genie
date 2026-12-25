from fastapi import FastAPI, HTTPException
from app.database import engine
from sqlalchemy import text

app = FastAPI()

@app.get("/db-check")

def check_database_connection():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))  
        return {"status": "Database connection successful"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")

