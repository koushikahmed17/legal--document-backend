"""
Mock legal document data
"""

from app.models import DocumentResult


LEGAL_DOCUMENTS: list[DocumentResult] = [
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
  
   
]


