import os
from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename
from rag_engine import EnterpriseRAGEngine

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Initialize RAG engine once at startup so the embedding model loads only once
rag_engine = EnterpriseRAGEngine()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_document():
    if "file" not in request.files:
        return jsonify({"error": "No file part in request."}), 400

    file = request.files["file"]
    if file.filename == "" or not file.filename.lower().endswith(".pdf"):
        return jsonify({"error": "Please upload a valid PDF file."}), 400

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    try:
        stats = rag_engine.build_index(filepath)
        return jsonify({
            "message": f"Indexed '{filename}' successfully.",
            "stats": stats
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/ask", methods=["POST"])
def ask_question():
    data = request.get_json()
    query = (data or {}).get("question", "").strip()

    if not query:
        return jsonify({"error": "Question cannot be empty."}), 400

    try:
        retrieved_chunks, retrieval_ms = rag_engine.retrieve(query, top_k=3)
        answer = rag_engine.generate_answer(query, retrieved_chunks)

        return jsonify({
            "answer": answer,
            "retrieval_latency_ms": retrieval_ms,
            "citations": [
                {
                    "page": c["page"],
                    "score": c["similarity_score"],
                    "snippet": c["text"][:180] + "..."
                }
                for c in retrieved_chunks
            ]
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)