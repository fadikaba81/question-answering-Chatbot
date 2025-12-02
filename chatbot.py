import streamlit as st
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS


# Declare variable
OPEN_API_KEY = os.getenv("OPENAI_TOKEN")  # Your OpenAI key

# App UI
st.header("📄 PDF Chatbot")

with st.sidebar:
    st.title("Upload PDF")
    file = st.file_uploader("Upload a PDF to ask questions", type="pdf")

# Extract text from PDF
text = ""
if file is not None:
    pdf_reader = PdfReader(file)
    for page in pdf_reader.pages:
        text += page.extract_text()

    # Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        separators=["\n"]
    )
    chunks = text_splitter.split_text(text)

else:
    st.info("📄 Please upload a PDF to start.")
    st.stop()

# Generate embeddings
embeddings = OpenAIEmbeddings(openai_api_key=OPEN_API_KEY)

# Store vectors in FAISS
vector_store = FAISS.from_texts(chunks, embeddings)

# Question input
user_question = st.text_input("🤔 Ask a question based on the PDF")

# Process question
if user_question:
    # Retrieve relevant chunks
    matches = vector_store.similarity_search(user_question, k=4)

    # Build context
    context = "\n\n".join(doc.page_content for doc in matches)

    # Ask LLM
    llm = ChatOpenAI(
        model="gpt-4o-mini", 
        api_key=OPEN_API_KEY,
        temperature= 0,
        max_completion_tokens=1000

    )
    prompt = (
        f"Answer the question using ONLY the context below.\n\n"
        f"Context:\n{context}\n\n"
         f"Question: {user_question}"
    )

    response = llm.invoke(prompt)

    st.subheader("💬 Answer")
    st.write(response.content)