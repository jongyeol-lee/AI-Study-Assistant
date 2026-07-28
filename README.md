# 📚 AI Study Assistant

PDF 문서를 업로드하면 AI가 문서를 분석하여 질문에 답변하는
RAG(Retrieval-Augmented Generation) 기반 AI 학습 도우미입니다.

> LangChain, OpenAI API, ChromaDB를 활용하여
> PDF 내용을 기반으로 정확한 답변을 제공합니다.

<p align="center">
    <img src="images/main.png" width="85%">
</p>

# PDF기능 테스트

<p align="center">
  <img src="images/pdf/01_pdf_upload.png" width="48%">
  <img src="images/pdf/03_same_pdf_cache.png" width="48%">
</p>

<p align="center">
<b>PDF 업로드</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
<b>동일 PDF 캐시 사용</b>
</p>

- PDF 업로드
- 텍스트 자동 추출
- Chunk 생성
- 동일한 PDF 업로드 시 Embedding 재생성 없이 캐시 사용


# RAG 질의 응답

<p align="center">
  <img src="images/pdf/02_rag_answer_1.png" width="48%">
  <img src="images/pdf/02_rag_answer_2.png" width="48%">
</p>

<p align="center">
<b>핵심 요약</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
<b>상세 설명</b>
</p>

- 문서를 검색(Retrieval)
- 관련 Chunk 선택
- GPT가 문맥 기반 답변 생성


# 🚀 성능 최적화

동일한 PDF를 반복해서 업로드하는 경우 불필요한 연산을 줄이기 위해 **2단계 캐시 전략(Two-Level Cache Strategy)**을 적용했습니다.

<p align="center">
  <img src="images/pdf/03_same_pdf_cache.png" width="48%">
  <img src="images/pdf/04_new_pdf_embedding.png" width="48%">
</p>

<p align="center">
<b>동일 PDF → 캐시 재사용</b>
&nbsp;&nbsp;&nbsp;&nbsp;
<b>새로운 PDF → 새로운 Embedding 생성</b>
</p>

## 1️⃣ Hash 기반 Chroma Vector DB 캐시

PDF의 **SHA-256 Hash**를 기준으로 문서를 식별하여, 동일한 PDF가 다시 업로드되면 기존에 생성된 **Chroma Vector DB**를 재사용하도록 구현했습니다.

**효과**
- Embedding 재생성 방지
- 문서 분석 시간 단축
- OpenAI Embedding API 호출 비용 절감

---

## 2️⃣ Hash 기반 RAG Chain 메모리 캐시

생성된 **RAG Chain**을 `st.session_state`에 **PDF Hash**를 Key로 저장하여, 동일한 PDF가 다시 업로드되면 기존 RAG Chain을 재사용하도록 구현했습니다.

**효과**
- Retriever 재생성 방지
- RAG Chain 생성 과정 생략
- 응답 준비 시간 단축

> 동일한 PDF는 캐시를 재사용하고, 새로운 PDF는 독립적으로 분석하여 성능과 정확성을 모두 고려하도록 설계했습니다.


# 이미지 기반 PDF 예외 처리

<p align="center">
<img src="images/pdf/05_image_pdf_error.png" width="48%">
<img src="images/pdf/06_image_pdf_error_message.png" width="48%">
</p>

<p align="center">
<b>기존 오류</b> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
<b>개선된 오류 메시지</b>
</p>

기존

Expected Embeddings to be non-empty...

↓

개선

텍스트를 추출하지 못했습니다.
현재는 이미지 기반 PDF를 지원하지 않습니다.

# 💬 최종 응답

<p align="center">
  <img src="images/pdf/02_rag_answer_2.png" width="85%">
</p>

사용자가 질문을 입력하면 Retriever가 PDF 문서에서 가장 관련성이 높은 내용을 검색하고,
검색된 Context를 기반으로 GPT가 최종 답변을 생성합니다.

AI Study Assistant는 단순한 질의응답이 아닌 **RAG(Retrieval-Augmented Generation)** 기반으로 문서의 내용을 참고하여 답변을 생성하므로, 문서와 관련된 정확하고 신뢰성 있는 정보를 제공합니다.

### 응답 특징

- 📄 PDF 문서의 내용을 기반으로 답변 생성
- 🔍 Retriever를 통해 관련성이 높은 Chunk 검색
- 🤖 GPT가 검색된 Context를 활용하여 최종 응답 생성
- 📝 핵심 요약과 상세 설명을 구분하여 가독성 향상
- 💻 코드 예시 및 목록을 활용한 구조적인 답변 제공
- ✅ 문서 기반 답변을 통해 Hallucination을 최소화

> PDF 검색(Retrieval)과 LLM 생성(Generation)을 결합하여 사용자의 질문에 대해 문서에 근거한 최종 응답을 제공합니다.