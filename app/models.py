"""
Data models for legal documents
"""

from typing import List
from pydantic import BaseModel


class DocumentResult(BaseModel):
    """Model for individual document result"""
    title: str
    summary: str


class QueryRequest(BaseModel):
    """Request model for search query"""
    query: str


class QueryResponse(BaseModel):
    """Response model for search results"""
    query: str
    results: List[DocumentResult]


