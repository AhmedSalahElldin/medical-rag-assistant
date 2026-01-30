"""RAG state definition for LangGraph"""
import uuid
from typing import List
from typing_extensions import TypedDict
from langchain_core.documents import Document

class RAGState(TypedDict, total=False):
    """State object for RAG workflow"""
    question: str
    retrieved_docs: List[Document]
    answer: str
