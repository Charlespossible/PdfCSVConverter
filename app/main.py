from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import upload
from app.config import settings
import os

# ensure directories exist
ios.makedirs(settings.UPLOAD_DIR, exist_ok=True)
ios.makedirs(settings.OUTPUT_DIR, exist_ok=True)

app = FastAPI(
    title="WAEC PDF Processor",
    description="Upload WAEC PDFs, remove watermarks, extract Q&A, export XLS/CSV.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router, prefix="/upload", tags=["upload"])