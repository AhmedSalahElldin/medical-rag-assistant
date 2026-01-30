"""Vector store module for document embedding and retrieval"""

from typing import List
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from pathlib import Path

class VectorStore:
    """Manages vector store operations"""
    
    def __init__(self, persist_directory: str = "data/vectorstore"):
        """Initialize vector store with OpenAI embeddings"""
        self.embedding = OpenAIEmbeddings()
        self.vectorstore = None
        self.retriever = None
        self.persist_path = Path(persist_directory)
    
    def save_vectorstore(self):
        """حفظ الـ vector store على القرص"""
        if self.vectorstore:
            self.persist_path.mkdir(parents=True, exist_ok=True)
            self.vectorstore.save_local(str(self.persist_path))
            print(f"✅ Saved to {self.persist_path}")
    
    def load_vectorstore(self) -> bool:
        """تحميل الـ vector store من القرص"""
        if self.persist_path.exists():
            self.vectorstore = FAISS.load_local(
                str(self.persist_path), 
                self.embedding,
                allow_dangerous_deserialization=True
            )
            self.retriever = self.vectorstore.as_retriever()
            print(f"✅ Loaded from {self.persist_path}")
            return True
        return False
    
    def create_vectorstore(self, documents: List[Document]):
        """Create vector store from documents"""
        self.vectorstore = FAISS.from_documents(documents, self.embedding)
        self.retriever = self.vectorstore.as_retriever()
    
    def create_or_load(self, documents: List[Document] = None):
        """تحميل إذا موجود، وإلا إنشاء جديد وحفظ"""
        if self.load_vectorstore():
            return  # تم التحميل من القرص
        
        if documents:
            self.create_vectorstore(documents)
            self.save_vectorstore()
    
    def get_retriever(self):
        """Get the retriever instance"""
        if self.retriever is None:
            raise ValueError("Vector store not initialized.")
        return self.retriever
    
    def retrieve(self, query: str, k: int = 4) -> List[Document]:
        """Retrieve relevant documents for a query"""
        if self.retriever is None:
            raise ValueError("Vector store not initialized.")
        return self.retriever.invoke(query)