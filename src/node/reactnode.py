"""LangGraph nodes for RAG workflow + ReAct Agent inside generate_content"""

import uuid
from typing import List, Optional
from src.state.rag_state import RAGState

from langchain_core.documents import Document
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent

# Wikipedia
import wikipedia


class RAGNodes:
    """Contains node functions for RAG workflow"""

    def __init__(self, retriever, llm):
        self.retriever = retriever
        self.llm = llm
        self._agent = None

    def retrieve_docs(self, state: RAGState) -> dict:
        """Classic retriever node"""
        docs = self.retriever.invoke(state["question"])
        return {
            "question": state["question"],
            "retrieved_docs": docs,
            "answer": ""
        }

    def _build_tools(self) -> list:
        """Build retriever + wikipedia tools"""
        
        retriever = self.retriever  # للوصول داخل الـ closure
        
        @tool
        def search_documents(query: str) -> str:
            """Search the indexed documents for relevant information."""
            docs = retriever.invoke(query)
            if not docs:
                return "No documents found."
            merged = []
            for i, d in enumerate(docs[:8], start=1):
                meta = d.metadata if hasattr(d, "metadata") else {}
                title = meta.get("title") or meta.get("source") or f"doc_{i}"
                merged.append(f"[{i}] {title}\n{d.page_content}")
            return "\n\n".join(merged)

        @tool
        def search_wikipedia(query: str) -> str:
            """Search Wikipedia for general knowledge about a topic."""
            try:
                results = wikipedia.search(query, results=3)
                if not results:
                    return "No Wikipedia results found."
                
                summaries = []
                for title in results[:2]:
                    try:
                        page = wikipedia.page(title, auto_suggest=False)
                        summaries.append(f"**{title}**\n{page.summary[:500]}...")
                    except:
                        continue
                return "\n\n".join(summaries) if summaries else "Could not fetch Wikipedia content."
            except Exception as e:
                return f"Wikipedia search failed: {str(e)}"

        return [search_documents, search_wikipedia]

    def _build_agent(self):
        """ReAct agent with tools"""
        tools = self._build_tools()
        system_prompt = """You are a friendly medical assistant. Follow these rules:

1. ALWAYS use 'search_documents' tool FIRST for EVERY question.
2. Base your answer on the documents retrieved.
3. Only use 'search_wikipedia' if 'search_documents' returns no results.

RESPONSE STYLE:
- Write in SIMPLE, easy-to-understand language (avoid complex medical jargon)
- Do NOT say "According to CMDT" or cite sources directly
- When mentioning medications, ALWAYS include:
  * Active ingredient (generic name)
  * Brand name in parentheses, e.g.: "ibuprofen (Advil, Motrin)"
  
EXAMPLES of drug names to include:
- Ketorolac (Toradol)
- Sumatriptan (Imitrex)
- Acetaminophen (Tylenol, Panadol)
- Ibuprofen (Advil, Motrin)
- Naproxen (Aleve)
- Diclofenac (Voltaren)

Make the response friendly and practical, like explaining to a patient."""
        self._agent = create_react_agent(self.llm, tools=tools, prompt=system_prompt)

    def generate_answer(self, state: RAGState) -> dict:
        """Generate answer using ReAct agent."""
        if self._agent is None:
            self._build_agent()

        result = self._agent.invoke({"messages": [HumanMessage(content=state["question"])]})

        messages = result.get("messages", [])
        answer: Optional[str] = None
        if messages:
            answer_msg = messages[-1]
            answer = getattr(answer_msg, "content", None)

        return {
            "question": state["question"],
            "retrieved_docs": state.get("retrieved_docs", []),
            "answer": answer or "Could not generate answer."
        }
