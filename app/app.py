import os
import tempfile

import streamlit as st
from langchain_core.runnables import RunnableSerializable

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

def save_uploaded_file(uploaded_file) -> str:
    """
    업로드한 PDF를 임시 파일로 저장하고
    저장된 파일 경로를 반환한다.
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
        pdf_path (str): 업로드한 PDF 파일 경로

    Returns:
        RunnableSerializable: 생성된 RAG Chain
    """

    chunks = load_pdf(pdf_path)

    vector_store, loaded_from_cache = create_vector_store(
        chunks,
        pdf_hash,
    )

    retriever = get_retriever(vector_store)

    chain = create_rag_chain(retriever)

    return chain, loaded_from_cache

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

    st.write(
        """
        PDF 문서를 업로드하면 AI가 문서를 분석하여
        질문에 답변하는 RAG 기반 AI Study Assistant입니다.
        """
    )

    uploaded_file = st.file_uploader(
        "PDF 파일을 업로드하세요.",
        type="pdf",
    )

    if (
        uploaded_file
        and (
            "pdf_name" not in st.session_state
            or uploaded_file.name != st.session_state.pdf_name
        )
    ):
        with st.spinner("PDF를 분석하는 중입니다. 잠시만 기다려주세요..."):

            pdf_path = None

            try:
                pdf_path = save_uploaded_file(uploaded_file)

                pdf_hash = calculate_pdf_hash(pdf_path)

                chain, loaded_from_cache = build_rag_chain(
                    pdf_path,
                    pdf_hash,                                        
                )

                st.session_state.chain = chain
                st.session_state.pdf_name = pdf_hash

                if loaded_from_cache:
                    st.info("📂 이전에 업로드한 파일입니다. 저장된 분석 데이터를 불러왔습니다.")
                else:
                    st.success("📄 새로운 파일을 분석하고 저장했습니다.")

            except Exception as e:
                st.error(f"PDF 분석 중 오류가 발생했습니다.\n\n{e}")
                return

            finally:
                if pdf_path and os.path.exists(pdf_path):
                    os.remove(pdf_path)

    if "chain" in st.session_state:

        question = st.text_input(
            "질문을 입력하세요.",
            placeholder="예: 이 PDF의 핵심 내용을 요약해줘.",
        )

        if question:
            with st.spinner("답변을 생성하는 중입니다..."):

                try:
                    answer = st.session_state.chain.invoke(question)

                except Exception as e:
                    st.error(f"답변 생성 중 오류가 발생했습니다.\n\n{e}")
                    return

            st.markdown("### 🤖 AI 답변")

            with st.container():
                st.markdown(answer)

if __name__ == "__main__":
    main()