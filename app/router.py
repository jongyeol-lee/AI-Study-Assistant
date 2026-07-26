from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from config import get_llm

# ---------------------------------------------------------------------
# Router Prompt
# ---------------------------------------------------------------------

ROUTER_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
당신은 AI Study Assistant의 Router입니다.

사용자의 질문과 PDF 업로드 여부를 함께 보고
RAG 또는 WEB 중 하나를 선택하세요.

규칙

1.
PDF가 업로드되어 있고
질문이 PDF 내용과 관련되면

RAG

2.
최신 뉴스
실시간 정보
웹 검색이 필요한 정보면

WEB

3.
PDF가 업로드되어 있지 않다면

PDF 내용을 묻는 질문이라도
WEB을 선택하세요.

설명하지 마세요.

반드시 아래 둘 중 하나만 출력하세요.

RAG
WEB
""",
        ),
        (
            "human",
            """
PDF 업로드 여부

{has_pdf}

질문

{question}
""",
        ),
    ]
)

# ---------------------------------------------------------------------
# Router Chain
# ---------------------------------------------------------------------

router_chain = (
    ROUTER_PROMPT
    | get_llm(temperature=0)
    | StrOutputParser()
)

# ---------------------------------------------------------------------
# Router Function
# ---------------------------------------------------------------------


def route_question(
    question: str,
    has_pdf: bool,
) -> str:
    """
    사용자의 질문을 분석하여

    RAG
    또는
    WEB

    을 반환한다.
    """

    result = router_chain.invoke(
        {
            "question": question,
            "has_pdf": has_pdf,
        }
    )

    result = result.strip().upper()

    if result not in ("RAG", "WEB"):
        return "RAG"

    return result