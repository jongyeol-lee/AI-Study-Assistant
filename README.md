## 테스트 결과

### 1. 텍스트 기반 PDF

- ![PDF 업로드](./images/01_pdf_upload.png)
- ![임베딩 생성] 
- ![질문 응답 성공](./images/02_rag_answer_1.png)

---

### 2. 이미지 기반 PDF

![오류처리](images/image_pdf_error.png)

현재는 PyPDFLoader를 사용하므로 이미지 기반 PDF는 지원하지 않습니다.

향후 OCR(Tesseract / RapidOCR)을 추가하여 지원할 예정입니다.