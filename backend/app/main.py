from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app.routes import analysis

# Built frontend assets are copied here by the deployment image.
STATIC_DIR = Path(__file__).resolve().parent.parent / "static"

# Initialize FastAPI app
app = FastAPI(
    title="Audio Signal Analyzer Pro",
    description="Advanced audio signal processing and classification API",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow frontend on localhost:3000
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(analysis.router)

@app.get("/")
async def root():
    """Serve the built frontend when present, otherwise report the API."""
    index = STATIC_DIR / "index.html"
    if index.is_file():
        return FileResponse(index)
    return {"message": "Audio Signal Analyzer Pro API", "version": "1.0.0"}


if STATIC_DIR.is_dir():
    app.mount("/", StaticFiles(directory=str(STATIC_DIR), html=True), name="frontend")
