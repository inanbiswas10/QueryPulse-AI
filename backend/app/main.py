import duckdb
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app = FastAPI (title = settings.PROJECT_NAME,version = settings.VERSION,description = "Autonomous SQL & BI Copilot for Messy Enterprise Data",)
app.add_middleware (CORSMiddleware,allow_origins = ["http://localhost:3000"],allow_credentials = True,allow_methods = ["*"],allow_headers = ["*"],)

@app.get ("/health",tags = ["System"])

def health_check () -> dict:
    
    # Verify API availability and in process DuckDB analytical engine

    conn = duckdb.connect (settings.DUCKDB_PATH)
    duckdb_version = conn.execute ("SELECT version ()").fetchone ()[0]
    conn.close ()
    return {"status": "healthy","service": settings.PROJECT_NAME,"version": settings.VERSION,"analytical_engine": f"DuckDB {duckdb_version}",}