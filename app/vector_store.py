from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_core.retrievers import BaseRetriever

IMAGE_PDF_ERROR = (
    "텍스트를 추출하지 못했습니다.\n"
    "현재는 이미지 기반 PDF(스캔본)는 지원하지 않습니다."
)

def create_vector_store(chunks: list[Document]) -> Chroma:
    """
    Document Chunk를 Embedding하여
    Chroma VectorDB를 생성한다.

    Args:
        chunks (list[Document]): 분할된 문서

    Returns:
        Chroma: 생성된 Vector Store
    """

    # 빈 chunk 검사
    if not chunks:
        raise ValueError(IMAGE_PDF_ERROR)

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=None,
    )

    return vector_store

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