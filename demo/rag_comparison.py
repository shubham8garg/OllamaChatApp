#!/usr/bin/env python3
"""RAG Comparison: Show difference between simple chat vs RAG-based chat."""
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
from ollama import chat

# Question about TechCorp (a fictional company)
question = "What is TechCorp's work schedule policy and learning budget?"

print("=" * 70)
print("QUESTION:", question)
print("=" * 70)

# ============= METHOD 1: Simple Chat (NO RAG) =============
print("\n📌 METHOD 1: Simple Chat (NO documents, no RAG)")
print("-" * 70)

response_simple = chat(
    model="qwen3:0.6b",
    messages=[
        {
            "role": "user",
            "content": question
        }
    ]
)

print("ANSWER (without RAG):")
print(response_simple['message']['content'])

# ============= METHOD 2: RAG Chat (WITH documents) =============
print("\n\n📌 METHOD 2: RAG-Based Chat (with document context)")
print("-" * 70)

# Load documents from docs/ folder
docs = []
docs_dir = "docs"
if os.path.isdir(docs_dir):
    for fname in sorted(os.listdir(docs_dir)):
        path = os.path.join(docs_dir, fname)
        if os.path.isfile(path) and fname.endswith('.txt'):
            with open(path, "r", encoding="utf-8") as f:
                docs.append((fname, f.read()))

if not docs:
    print(f"No documents in {docs_dir}/. Add .txt files there for RAG demo.")
    exit(1)

# Retrieve top docs matching the query
texts = [text for _, text in docs]
vectorizer = TfidfVectorizer(stop_words="english")
tfidf = vectorizer.fit_transform(texts)
q_vec = vectorizer.transform([question])
scores = linear_kernel(q_vec, tfidf).flatten()
top_idx = scores.argsort()[::-1][:3]

# Build context from retrieved docs
context = "Retrieved documents:\n"
for i in top_idx:
    snippet = docs[i][1][:300].replace("\n", " ")
    context += f"\n📄 {docs[i][0]} (relevance: {scores[i]:.2f})\n{snippet}...\n"

# Ask Ollama with context
response_rag = chat(
    model="qwen3:0.6b",
    messages=[
        {
            "role": "user",
            "content": f"{context}\n\nQuestion: {question}\n\nAnswer using ONLY the documents above. Be specific and cite the document names."
        }
    ]
)

print("RETRIEVED DOCUMENTS:")
print(context)
print("\nANSWER (with RAG):")
print(response_rag['message']['content'])

# ============= COMPARISON =============
print("\n\n" + "=" * 70)
print("🔍 KEY DIFFERENCE:")
print("=" * 70)
print("❌ Without RAG: Model guesses generic answers (might be wrong)")
print("✅ With RAG:   Model uses actual documents (specific & accurate)")
print("\nFor custom companies/projects, students NEED RAG!")
print("=" * 70)
