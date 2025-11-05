"""
Legal Document Search Portal - Backend
FastAPI application with mock legal document search functionality
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import generate

# Initialize FastAPI app
app = FastAPI(
    title="Legal Document Search Portal",
    description="Mock legal document search API",
    version="1.0.0"
)

# Configure CORS to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(generate.router)


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Legal Document Search Portal API",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


