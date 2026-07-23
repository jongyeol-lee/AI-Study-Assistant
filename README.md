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


# 새로운 PDF 업로드

<p align="center">
<img src="images/pdf/04_new_pdf_embedding.png" width="70%">
</p>

다른 PDF가 업로드되면 기존 VectorDB를 재사용하지 않고
새로운 Embedding을 생성합니다.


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

