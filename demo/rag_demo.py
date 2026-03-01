#!/usr/bin/env python3
"""RAG demo: retrieve relevant docs and ask Ollama with context."""
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
from ollama import chat

# Load documents from docs/ folder
docs = []
docs_dir = "docs"
if os.path.isdir(docs_dir):
    for fname in sorted(os.listdir(docs_dir)):
        path = os.path.join(docs_dir, fname)
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                docs.append((fname, f.read()))

if not docs:
    print(f"No documents in {docs_dir}/. Add .txt files there for RAG demo.")
    exit(1)

# Retrieve top docs matching the query
query = "What is important about Python programming language?"
texts = [text for _, text in docs]
vectorizer = TfidfVectorizer(stop_words="english")
tfidf = vectorizer.fit_transform(texts)
q_vec = vectorizer.transform([query])
scores = linear_kernel(q_vec, tfidf).flatten()
top_idx = scores.argsort()[::-1][:3]

# Build context from retrieved docs
context = "Retrieved documents:\n"
for i in top_idx:
    snippet = docs[i][1][:200].replace("\n", " ")
    context += f"-- {docs[i][0]}\n{snippet}\n\n"

# Ask Ollama with context
response = chat(
    model="qwen3:0.6b",
    messages=[
        {
            "role": "user",
            "content": f"{context}\nQuestion: {query}\nAnswer using the documents above and cite sources."
        }
    ]
)

print("--- RAG Answer ---")
print(response['message']['content'])
