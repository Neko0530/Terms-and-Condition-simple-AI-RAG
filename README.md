# 🧠 Lightweight RAG System (From Scratch)

A simple yet powerful **Retrieval-Augmented Generation (RAG)** system built from scratch in Python — designed to demonstrate how modern AI assistants retrieve knowledge from documents before generating answers.

## 🚀 Project Overview
This project implements a full RAG pipeline without heavy frameworks to show core intuition behind AI retrieval systems.

## 🏗️ Pipeline
Document Ingestion → Chunking → Retrieval → Answer Generation

## ⚙️ Features
- Document loading (custom + fallback)
- Text chunking with overlap
- Token-based similarity retrieval
- Grounded answer generation
- Refusal when context is missing

## 🧰 Tech Stack
- Python (no external ML libraries)
- math, re, collections, typing

## ▶️ How to Run
```bash
python rag_system.py
```

Define 3 questions in the script and execute.

## 📊 Example Use Cases
- Terms & Conditions Q&A
- Policy document search
- Compliance assistants

## 🔮 Future Improvements
- FAISS / Chroma vector DB
- Sentence-BERT embeddings
- OpenAI / Groq LLM integration
- FastAPI deployment

## 👨‍💻 Author
Built as a learning project to demonstrate real-world RAG system design.
