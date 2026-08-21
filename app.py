from flask import Flask, request, jsonify, render_template
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings, HuggingFacePipeline
from langchain.chains import RetrievalQA
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

app = Flask(__name__)

# ==============================
# 1. Load FAISS (your saved data)
# ==============================
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

db = FAISS.load_local(
    "faiss_store",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = db.as_retriever(search_kwargs={"k": 3})

# ==============================
# 2. Load LLM (Flan-T5)
# ==============================
model_name = "google/flan-t5-small"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

pipe = pipeline(
    "text2text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=150,
    do_sample=False
)

llm = HuggingFacePipeline(pipeline=pipe)

# ==============================
# 3. Create RAG Chain
# ==============================
chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    return_source_documents=True
)

# ==============================
# 4. Routes
# ==============================

@app.route("/")
def home():
    # THIS WAS MISSING — index.html was never being served
    return render_template("index.html")

@app.route("/qa", methods=["POST"])
def qa():
    data = request.get_json()
    query = data.get("query", "").strip()

    if not query:
        return jsonify({"error": "Empty query"}), 400

    try:
        # chain.run() is deprecated in newer langchain -> use invoke()
        result = chain.invoke({"query": query})
        answer = result["result"]
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    return jsonify({
        "query": query,
        "answer": answer
    })

# ==============================
# 5. Run Server
# ==============================
if __name__ == "__main__":
    app.run(debug=True)