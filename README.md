# 🤖 RAG PDF Chatbot

A Retrieval-Augmented Generation (RAG) based chatbot that allows users to upload PDF documents and ask questions based on the document content.

## 🚀 Features

* Upload one or more PDF files
* Extracts text from PDFs
* Splits text into chunks using LangChain
* Creates vector embeddings using HuggingFace
* Stores embeddings in FAISS vector database
* Retrieves relevant context for user questions
* Generates answers using Ollama (Phi-3)

## 🛠️ Technologies Used

* Python
* Flask
* LangChain
* FAISS
* HuggingFace Embeddings
* Ollama
* PyPDF
* HTML
* CSS

## 📂 Project Structure

* app.py
* templates/
* static/
* Requirements.txt

## ⚙️ How to Run

1. Install dependencies

```bash
pip install -r Requirements.txt
```

2. Install Ollama and pull Phi-3

```bash
ollama pull phi3
```

3. Run the application

```bash
python app.py
```

4. Open:

```text
http://127.0.0.1:5000
```

## 👨‍💻 Author

Rathnavath Sai Manikanth
