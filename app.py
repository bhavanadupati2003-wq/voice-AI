import streamlit as st

from pdf_loader import load_pdf
from rag import create_vector_store
from rag import ask_rag

from voice import listen
from voice import speak

st.title("Voice RAG Assistant")

pdf = st.file_uploader(
    "Upload PDF",
    type="pdf"
)

if pdf:

    text = load_pdf(pdf)

    create_vector_store(text)

    st.success("PDF Loaded")

if st.button("Ask by Voice"):

    query = listen()

    st.write("You Asked:")
    st.write(query)

    answer = ask_rag(query)

    st.write("AI Answer:")
    st.write(answer)

    speak(answer)