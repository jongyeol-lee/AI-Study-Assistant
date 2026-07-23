from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

IMAGE_PDF_ERROR = (
    "텍스트를 추출하지 못했습니다.\n"
    "현재는 이미지 기반 PDF(스캔본)는 지원하지 않습니다."
)

def load_pdf(file_path: str) -> list[Document]:
    """
    PDF 파일을 읽고,
    Chunk로 분할하여 반환한다.

    Args:
    file_path (str): PDF 파일 경로

    Returns:
        list: 분할된 Document 객체 리스트
    """

    #PDF 읽기
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    #문서 분할
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
    )

    chunks = text_splitter.split_documents(documents)

    valid_chunks = [
        chunk
        for chunk in chunks
        if chunk.page_content.strip()
    ]

    if not valid_chunks:
        raise ValueError(IMAGE_PDF_ERROR)

    return valid_chunks