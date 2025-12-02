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
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
pip install -r requirements.txt
