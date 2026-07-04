from sentinel_project.rag.retriever import retriever

print("Retriever object:", retriever)
print("Retriever type:", type(retriever))
print("Methods:", dir(retriever))

docs = retriever.search("High CPU usage")

print("=" * 50)

for i, doc in enumerate(docs, start=1):
    print(f"\nDocument {i}")
    print(doc.page_content)