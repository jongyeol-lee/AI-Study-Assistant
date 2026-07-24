from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
from langchain_openai import ChatOpenAI

load_dotenv()



HASH_CHUNK_SIZE = 8192
BASE_DIR = Path(__file__).resolve().parent
VECTOR_DB_DIR = BASE_DIR / "data" / "chroma"


IMAGE_PDF_ERROR = (
    "텍스트를 추출하지 못했습니다.\n"
    "현재는 이미지 기반 PDF(스캔본)는 지원하지 않습니다."
)


# ==========================
# OpenAI 설정
# ==========================

MODEL_NAME = "gpt-4o-mini"
EMBEDDING_MODEL = "text-embedding-3-small"

DEFAULT_TEMPERATURE = 0.3
DEFAULT_MAX_TOKENS = 1000

def get_llm(
    temperature=DEFAULT_TEMPERATURE,
    max_tokens=DEFAULT_MAX_TOKENS,
):
    """
    LangChain ChatOpenAI 객체를 생성하여 반환한다.
    """
    return ChatOpenAI(
        model=MODEL_NAME,
        temperature=temperature,
        max_tokens=max_tokens,
    )


def get_openai_client():
    """
    OpenAI Client를 생성하여 반환한다.
    """
    return OpenAI()



# ==========================
# LangChain 설정
# ==========================



# ==========================
# Chroma 설정
# ==========================