import os
import tempfile

import streamlit as st
from langchain_core.runnables import RunnableSerializable
from streamlit.runtime.uploaded_file_manager import UploadedFile

from router import route_question
from tools import web_search
from pdf_loader import load_pdf
from rag import create_rag_chain
from utils import calculate_pdf_hash
from vector_store import(
    create_vector_store,
    get_retriever,
)

# ---------------------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------------------

def save_uploaded_file(
    uploaded_file: UploadedFile,
) -> str:

    """
    임시 PDF 파일을 생성하고
    파일 경로를 반환한다.
    """

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as temp_file:
        temp_file.write(uploaded_file.getbuffer())

    return temp_file.name

#------------------------------------------------------


def build_rag_chain(
    pdf_path: str,
    pdf_hash: str,
) -> tuple[RunnableSerializable, bool]:
    
    """
    PDF를 이용하여 RAG Chain을 생성한다.

    Args:
        pdf_path (str): 
            업로드한 PDF 파일 경로

        pdf_hash (str):
            PDF 내용 기반 SHA-256 Hash

    Returns:
        tuple[RunnableSerializable,bool]: 
            생성된 RAG Chain과
            Chroma 캐시 사용 여부
    """

    chunks = load_pdf(pdf_path)

    vector_store, loaded_from_cache = create_vector_store(
        chunks,
        pdf_hash,
    )

    retriever = get_retriever(vector_store)

    chain = create_rag_chain(retriever)

    return chain, loaded_from_cache

#------------------------------------------------------


def get_or_create_chain(
    uploaded_file: UploadedFile,
) -> RunnableSerializable:
    
    """
    업로드한 PDF의 Hash를 확인하여
    기존 RAG Chain을 재사용하거나 새로 생성한다.
    """

    pdf_path = None

    try:
        pdf_path = save_uploaded_file(uploaded_file)

        # PDF 내용 기반 Hash 생성
        pdf_hash = calculate_pdf_hash(pdf_path)

        # 이미 생성된 Chain 재사용
        if pdf_hash in st.session_state.chains:

            st.info("⚡ 이전에 분석한 PDF입니다. 저장된 RAG Chain을 재사용했습니다.")

            return st.session_state.chains[pdf_hash]

        # 새로운 Chain 생성
        with st.spinner("PDF를 분석하는 중입니다. 잠시만 기다려주세요..."):

            chain, loaded_from_cache = build_rag_chain(
                pdf_path,
                pdf_hash,
            )

        # 생성된 Chain을 Hash 기반 메모리 캐시에 저장
        st.session_state.chains[pdf_hash] = chain


        if loaded_from_cache:
            st.info("📂 이전에 업로드한 파일입니다. 저장된 분석 데이터를 불러왔습니다.")
        else:
            st.success("📄 새로운 파일을 분석하고 저장했습니다.")

        return chain

    finally:
        if pdf_path and os.path.exists(pdf_path):
            os.remove(pdf_path)


# ---------------------------------------------------------------------
# Answer Generator
# ---------------------------------------------------------------------

def generate_answer(
    question: str,
    has_pdf: bool,
) -> str:
    """
    Router를 통해 질문을 분석하고
    RAG 또는 Web Search를 실행하여 답변을 반환한다.
    """

    mode = route_question(
        question=question,
        has_pdf=has_pdf,
    )

    if mode == "RAG":

        if not has_pdf:
            raise ValueError("📄 먼저 PDF를 업로드해주세요.")

        return st.session_state.chain.invoke(question)

    if mode == "WEB":
        return web_search(question)

    raise RuntimeError("질문을 처리할 수 없습니다.")


# ---------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------


def main():
    """
    AI Study Assistant 메인 함수
    """

    st.set_page_config(
        page_title="AI Study Assistant",
        page_icon="📚",
        layout="wide",
    )

    st.title("📚 AI Study Assistant")

    # ---------------------------------------------------------------------
    # Session State
    # ---------------------------------------------------------------------

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "chains" not in st.session_state:
        st.session_state.chains = {}

    st.write(
        """
        PDF 문서를 분석하거나 최신 정보를 검색하여
        학습을 도와주는 AI Study Assistant입니다.
        """
    )

    uploaded_file = st.file_uploader(
        "PDF 파일을 업로드하세요.",
        type="pdf",
    )
    

    if uploaded_file:

        try:
            st.session_state.chain = get_or_create_chain(uploaded_file)

        except Exception as e:
            st.error(f"PDF 분석 중 오류가 발생했습니다.\n\n{e}")
            return


    # ---------------------------------------------------------------------
    # 이전 대화 출력
    # ---------------------------------------------------------------------

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    
    # 질문 입력창은 항상 표시
    question = st.chat_input(
        "PDF 내용이나 최신 AI 정보를 질문해보세요."
    )

    if question:

        # 사용자 질문 출력
        with st.chat_message("user"):
            st.markdown(question) 

        # 사용자 질문 저장    
        st.session_state.messages.append(
            {
                "role": "user",
                "content": question,
            }
        )      

        has_pdf = "chain" in st.session_state

        try:

            with st.chat_message("assistant"):

                with st.spinner("답변을 생성하는 중입니다..."):

                    answer = generate_answer(
                        question=question,
                        has_pdf=has_pdf,
                    )

                st.markdown(answer)

        except ValueError as e:

            st.warning(str(e))
            return

        except Exception as e:

            st.error(f"답변 생성 중 오류가 발생했습니다.\n\n{e}")
            return

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer,
            }
        )

if __name__ == "__main__":
    main()