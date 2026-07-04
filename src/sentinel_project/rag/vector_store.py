from pathlib import Path

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma

from sentinel_project.rag.embeddings import embedding_model


class KnowledgeBase:

    def __init__(self):
        project_root = Path(__file__).resolve().parents[3]

        self.knowledge_path = project_root / "knowledge"
        self.persist_directory = project_root / "vector_db"

    def build(self):

        print("Loading knowledge files...")

        loader = DirectoryLoader(
            path=str(self.knowledge_path),
            glob="**/*.md",
            loader_cls=TextLoader,   # ⭐ Important
            show_progress=True,
        )

        documents = loader.load()

        print(f"Loaded {len(documents)} document(s)")

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100,
        )

        chunks = splitter.split_documents(documents)

        print(f"Created {len(chunks)} chunks")

        Chroma.from_documents(
            documents=chunks,
            embedding=embedding_model,
            persist_directory=str(self.persist_directory),
        )

        print("\nKnowledge Base Created Successfully!")