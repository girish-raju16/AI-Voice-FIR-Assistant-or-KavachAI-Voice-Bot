from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routes import admin
from seed import seed_database

# Create tables
Base.metadata.create_all(bind=engine)

# Hackathon: Seed Database on startup
seed_database()

app = FastAPI(title="AI Voice FIR Assistant API")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(admin.router, prefix="/api/admin", tags=["Admin"])

@app.get("/")
def read_root():
    return {"status": "ok", "message": "AI Voice FIR Assistant Backend is running."}
