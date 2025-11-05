"""
Legal Document Search Portal - Backend
FastAPI application with mock legal document search functionality
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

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


# Request and response models
class QueryRequest(BaseModel):
    """Request model for search query"""
    query: str


class DocumentResult(BaseModel):
    """Model for individual document result"""
    title: str
    summary: str


class QueryResponse(BaseModel):
    """Response model for search results"""
    query: str
    results: List[DocumentResult]


# Mock legal document database
LEGAL_DOCUMENTS = [
    DocumentResult(
        title="Contract Law",
        summary="Rules about agreements and obligations between parties, including offer, acceptance, consideration, and enforceability."
    ),
    DocumentResult(
        title="Property Law",
        summary="Regulations about ownership and transfer of property, including real estate, personal property rights, and land use."
    ),
    DocumentResult(
        title="Criminal Law",
        summary="Defines crimes and their punishments, including felony and misdemeanor classifications and legal procedures."
    ),
    DocumentResult(
        title="Family Law",
        summary="Legal matters related to family relationships, including marriage, divorce, custody, and domestic partnerships."
    ),
    DocumentResult(
        title="Intellectual Property Law",
        summary="Protection of creative works and inventions through patents, trademarks, copyrights, and trade secrets."
    ),
    DocumentResult(
        title="Employment Law",
        summary="Rights and obligations in the workplace, including labor standards, discrimination, and workplace safety regulations."
    ),
    DocumentResult(
        title="Immigration Law",
        summary="Regulations governing entry, residence, and citizenship status of individuals in a country."
    ),
    DocumentResult(
        title="Environmental Law",
        summary="Legal framework for environmental protection, pollution control, and natural resource management."
    ),
]


@app.post("/generate", response_model=QueryResponse)
async def generate_documents(request: QueryRequest):
    """
    Search for legal documents based on user query
    
    Args:
        request: QueryRequest containing the search query
        
    Returns:
        QueryResponse with matching legal documents
        
    Logic:
        - If query matches any document titles (case-insensitive, partial match), return all matching documents
        - Otherwise, return all available documents
    """
    query = request.query.strip().lower()
    
    # Check if query matches any title (case-insensitive, partial match)
    # Collect all matching documents instead of just the first one
    matched_documents = []
    for doc in LEGAL_DOCUMENTS:
        if query in doc.title.lower():
            matched_documents.append(doc)
    
    if matched_documents:
        # Return all matching documents
        results = matched_documents
    else:
        # Return all documents if no specific match
        results = LEGAL_DOCUMENTS
    
    return QueryResponse(
        query=request.query,
        results=results
    )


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

