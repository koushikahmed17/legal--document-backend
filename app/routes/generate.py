"""
Search/generate route for legal documents
"""

from fastapi import APIRouter
from app.models import QueryRequest, QueryResponse
from app.utils.mock_data import LEGAL_DOCUMENTS

router = APIRouter()


@router.post("/generate", response_model=QueryResponse)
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

