from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_core.retrievers import BaseRetriever

from config import (
    EMBEDDING_MODEL,
    IMAGE_PDF_ERROR,
    VECTOR_DB_DIR,
)


# ---------------------------------------------------------------------
# Vector Store
# ---------------------------------------------------------------------
def create_vector_store(
        chunks: list[Document],
        pdf_hash: str,
    ) -> tuple[Chroma, bool]:
    """
    Document Chunk를 Embedding하여
    Chroma VectorDB를 생성한다.

    Args:
        chunks (list[Document]): 분할된 문서

    Returns:
        tuple[Chroma, bool]:
        생성된 Vector Store와
        캐시 로드 여부
    """

    # 빈 chunk 검사
    if not chunks:
        raise ValueError(IMAGE_PDF_ERROR)

    embeddings = OpenAIEmbeddings(
        model=EMBEDDING_MODEL
    )

    persist_directory = VECTOR_DB_DIR / pdf_hash

    if persist_directory.exists():

        vector_store = Chroma(
            persist_directory=str(persist_directory),
            embedding_function=embeddings,
        )

        loaded_from_cache = True

    else:

        persist_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            persist_directory=str(persist_directory),
        )

        loaded_from_cache = False

    return vector_store, loaded_from_cache
    


# ---------------------------------------------------------------------
# Retriever
# ---------------------------------------------------------------------
def get_retriever(
    vector_store: Chroma
) -> BaseRetriever:
    """
    Vector Store에서
    유사도 검색을 수행하는 Retriever를 생성한다.

    Args:
        vector_store (Chroma): Vector Store

    Returns:
        Retriever
    """

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    return retriever



