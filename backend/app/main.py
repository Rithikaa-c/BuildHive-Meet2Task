"""
Meet2Task - Meeting Notes Action Item Extractor
FastAPI backend application entry point.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import extract, chat

app = FastAPI(
    title="Meet2Task API",
    description="Meeting Notes Action Item Extractor",
    version="1.0.0",
)

# CORS middleware - allow frontend to call API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(extract.router, prefix="/api")
app.include_router(chat.router, prefix="/api")


@app.get("/")
async def root():
    """Health check / API root."""
    return {"message": "Meet2Task API", "status": "ok"}
