# 🏥 Medical RAG Assistant

<div align="center">

![Python](https://img.shields.io/badge/Python-3.13+-blue?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-latest-green?logo=chainlink&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red?logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-purple?logo=openai&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

**An intelligent medical assistant powered by RAG (Retrieval-Augmented Generation) that provides accurate medical information from trusted sources.**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Architecture](#-architecture) • [Contributing](#-contributing)

</div>

---

## 🌟 Features

- 🔍 **Smart Medical Search** - Retrieves information from indexed medical textbooks (CMDT 2023)
- 💊 **Drug Information** - Provides both generic names and brand names for medications
- 🌐 **Multi-Source** - Combines PDF documents and web sources for comprehensive answers
- 🤖 **ReAct Agent** - Uses LangGraph's ReAct pattern for intelligent tool selection
- 💾 **Persistent Storage** - Saves vector embeddings to disk for fast subsequent queries
- 🎨 **Beautiful UI** - Clean Streamlit interface for easy interaction
- 🌍 **Multilingual** - Supports both English and Arabic queries

## 📸 Screenshot

<div align="center">
<img src="docs/screenshot.png" alt="Medical RAG Assistant Screenshot" width="800"/>
</div>

## 🏗️ Architecture

```mermaid
graph LR
    A[User Query] --> B[Streamlit UI]
    B --> C[LangGraph Workflow]
    C --> D[Retriever Node]
    D --> E[FAISS VectorStore]
    E --> F[Retrieved Docs]
    F --> G[ReAct Agent]
    G --> H[search_documents]
    G --> I[search_wikipedia]
    H --> J[LLM GPT-4o]
    I --> J
    J --> K[Response]
    K --> B
```

## 📁 Project Structure

```
Medicine-rag/
├── 📂 src/
│   ├── 📂 config/
│   │   └── config.py          # Configuration settings
│   ├── 📂 document_ingestion/
│   │   └── document_processor.py  # PDF & URL loading
│   ├── 📂 vectorstore/
│   │   └── vectorstore.py     # FAISS vector operations
│   ├── 📂 graph_builder/
│   │   └── graph_builder.py   # LangGraph workflow
│   ├── 📂 node/
│   │   └── reactnode.py       # ReAct agent nodes
│   └── 📂 state/
│       └── rag_state.py       # State definitions
├── 📂 data/
│   ├── CMDT-2023.pdf          # Medical textbook
│   ├── url.txt                # URLs to index
│   └── 📂 vectorstore/        # Cached embeddings
├── streamlit_app.py           # Main Streamlit app
├── main.py                    # CLI interface
├── pyproject.toml             # Project dependencies
└── README.md
```

## 🚀 Installation

### Prerequisites

- Python 3.13+
- OpenAI API Key
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

### Quick Start

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/medicine-rag.git
   cd medicine-rag
   ```

2. **Install dependencies**

   Using uv (recommended):

   ```bash
   uv sync
   ```

   Using pip:

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your OpenAI API key:

   ```
   OPENAI_API_KEY=sk-your-api-key-here
   ```

4. **Add your medical documents**
   - Place PDF files in the `data/` folder
   - Add URLs to `data/url.txt` (one per line)

5. **Run the application**
   ```bash
   streamlit run streamlit_app.py
   ```

## 💡 Usage

### Web Interface (Recommended)

```bash
streamlit run streamlit_app.py
```

Open your browser at `http://localhost:8501`

### Command Line Interface

```bash
python main.py
```

### Example Queries

- "What are the symptoms of diabetes?"
- "How to treat hypertension?"
- "What causes migraine headaches?"
- "ما هي أعراض ارتفاع ضغط الدم؟"

## ⚙️ Configuration

Edit `src/config/config.py` to customize:

| Setting         | Description                   | Default         |
| --------------- | ----------------------------- | --------------- |
| `CHUNK_SIZE`    | Text chunk size for splitting | 500             |
| `CHUNK_OVERLAP` | Overlap between chunks        | 50              |
| `LLM_MODEL`     | Language model to use         | `openai:gpt-4o` |

## 🔧 Tech Stack

| Technology    | Purpose                          |
| ------------- | -------------------------------- |
| **LangChain** | Document loading, text splitting |
| **LangGraph** | Agent workflow orchestration     |
| **FAISS**     | Vector similarity search         |
| **OpenAI**    | Embeddings & LLM (GPT-4o)        |
| **Streamlit** | Web user interface               |
| **Wikipedia** | Additional knowledge source      |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool is for **educational purposes only**. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider for medical concerns.

## 🙏 Acknowledgments

- [CMDT 2023](https://accessmedicine.mhmedical.com/) - Current Medical Diagnosis & Treatment
- [LangChain](https://langchain.com/) - LLM application framework
- [LangGraph](https://langchain-ai.github.io/langgraph/) - Agent workflow framework
- [OpenAI](https://openai.com/) - GPT-4o language model

---

<div align="center">
Made with ❤️ for better healthcare information access
</div>
