# 📄 PDF Question-Answering Chatbot (Streamlit + LangChain + OpenAI)

This project is a simple chatbot that allows users to upload a PDF and ask natural-language questions about its contents.  
The application extracts text from the PDF, splits it into chunks, generates embeddings, stores them in a FAISS vector store, and retrieves the most relevant sections to answer the user’s question using an OpenAI model.

---

## 🚀 Features
- Upload any PDF document
- Extract full text automatically
- Split text into overlapping chunks for better retrieval
- Embed chunks using OpenAI embeddings
- Store & query embeddings using FAISS
- Answer questions using only the information inside the PDF
- Fast and lightweight Streamlit UI

---

## 🧰 Tech Stack
| Component | Technology |
|----------|------------|
| UI | Streamlit |
| PDF Parser | PyPDF2 |
| Embeddings | OpenAI |
| Vector Store | FAISS |
| LLM | GPT-4o-mini via LangChain-OpenAI |
| Chunking | LangChain Text Splitters |

---

## 📦 Installation

```bash
git clone git@github.com:fadikaba81/question-answering-Chatbot.git
cd question-answering-Chatbot
pip install -r requirements.txt
pip install streamlit PyPDF2 langchain-openai langchain-text-splitters langchain-community faiss-cpu
export OPENAI_TOKEN="your-api-key"
```

```mermaid
flowchart TD

A[User Uploads PDF] --> B[Extract Text with PyPDF2]
B --> C[Recursive Text Splitter]
C --> D[OpenAI Embeddings]
D --> E[FAISS Vector Store]

F[User Asks Question] --> G[Similarity Search in FAISS]
G --> H[Relevant Chunks Returned]

H --> I[ChatOpenAI GPT-4o-mini]
I --> J[Final Answer Displayed in Streamlit]
```

```
├── chatbot.py
├── README.md
├── requirements.txt  (optional)
└── .env              (optional)
```

![alt text](image.png)