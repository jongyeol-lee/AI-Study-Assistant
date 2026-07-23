from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.retrievers import BaseRetriever
from langchain_core.runnables import RunnableSerializable

from config import get_llm
from prompts import get_system_prompt

def format_docs(docs: list[Document]) -> str:
    """
    Retriever가 검색한 Document를
    하나의 문자열로 변환한다.
    """

    return "\n\n".join(
        doc.page_content
        for doc in docs
    )

def create_rag_chain(
    retriever: BaseRetriever,
) -> RunnableSerializable:
    """
    Retriever, Prompt, LLM을 연결하여
    질문 응답을 위한 RAG Chain을 생성한다.
    """

    rag_prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                get_system_prompt()
            ),
            (
                "human",
                """
                사용자 질문:
                {question}

                검색된 문서:
                {context}
                """
            ),
        ]
    )

    llm = get_llm()

    chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough(),
        }
        | rag_prompt
        | llm
        | StrOutputParser()
    )

    return chain