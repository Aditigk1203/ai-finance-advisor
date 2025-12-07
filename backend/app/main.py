# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app import models
from app.routers import users, transactions


# Create all tables on startup (for dev). In prod you'd use migrations.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Financial Advisor Backend",
    version="0.1.0",
)

# Allow frontend (React) to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in dev we keep this open; later we can restrict
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(transactions.router)


@app.get("/")
def read_root():
    return {"message": "Backend is running 🚀"}
