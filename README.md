# Voice RAG Assistant

A Voice-enabled Retrieval Augmented Generation (RAG) application built using Python, Streamlit, FAISS, Sentence Transformers, and Google Gemini.

## Features

* Upload PDF documents
* Convert documents into embeddings
* Store embeddings using FAISS Vector Database
* Ask questions using voice or text
* Retrieve relevant document context
* Generate intelligent answers using Gemini AI
* Text-to-Speech support

## Tech Stack

* Python
* Streamlit
* FAISS
* Sentence Transformers
* Google Gemini API
* Speech Recognition
* pyttsx3

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project Architecture

PDF Upload → Chunking → Embeddings → FAISS Retrieval → Gemini → Voice/Text Response

## Author

Bhavana Dupati
