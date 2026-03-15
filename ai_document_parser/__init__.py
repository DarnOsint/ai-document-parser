"""AI Document Parser — Extract structured data from unstructured documents."""

from ai_document_parser.parser import DocumentParser
from ai_document_parser.schema import DocumentSchema
from ai_document_parser.output import ParsedDocument
from ai_document_parser.extractors.invoice import InvoiceExtractor
from ai_document_parser.extractors.resume import ResumeExtractor
from ai_document_parser.extractors.contract import ContractExtractor

__all__ = [
    "DocumentParser",
    "DocumentSchema",
    "ParsedDocument",
    "InvoiceExtractor",
    "ResumeExtractor",
    "ContractExtractor",
]

__version__ = "0.1.0"
