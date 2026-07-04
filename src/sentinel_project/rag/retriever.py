from pathlib import Path

from langchain_chroma import Chroma

from sentinel_project.rag.embeddings import embedding_model


class Retriever:

    def __init__(self):

        project_root = Path(__file__).resolve().parents[3]

        persist_directory = project_root / "vector_db"

        self.vector_db = Chroma(
            persist_directory=str(persist_directory),
            embedding_function=embedding_model,
        )

    def search(
        self,
        query: str,
        k: int = 3,
    ):

        return self.vector_db.similarity_search(
            query,
            k=k,
        )


retriever = Retriever()