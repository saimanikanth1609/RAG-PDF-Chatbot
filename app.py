import os
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_ollama import OllamaLLM

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"

# Load local LLM
llm = OllamaLLM(model="phi3")


@app.route("/", methods=["GET", "POST"])
def home():

    answer = None
    context = None

    if request.method == "POST":

        pdf_files = request.files.getlist("pdf")
        question = request.form.get("question")

        text = ""

        # Read multiple PDFs
        for pdf in pdf_files:
            if pdf.filename != "":
                filename = secure_filename(pdf.filename)
                filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                pdf.save(filepath)

                reader = PdfReader(filepath)

                for page in reader.pages:
                    extracted = page.extract_text()
                    if extracted:
                        text += extracted

        # Split text into chunks
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = splitter.split_text(text)

        # Create embeddings
        embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )

        # Create FAISS vector database
        vectorstore = FAISS.from_texts(chunks, embeddings)

        if question:
            docs = vectorstore.similarity_search(question, k=2)

            context = docs[0].page_content

            prompt = f"""
Answer the question using only the context below.

Context:
{context}

Question:
{question}
"""

            answer = llm.invoke(prompt)

    return render_template("index.html", answer=answer, source=context)


if __name__ == "__main__":
    app.run(debug=True)