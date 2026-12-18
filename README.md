# AI Study Assistant · PDF와 웹을 활용한 학습 도우미

강의 자료의 설명을 다시 찾을 때는 PDF를, 자료 작성 이후 달라진 내용을 물을 때는 웹을 검색하는 Streamlit 앱입니다. 질문과 PDF 사용 가능 여부를 보고 언어 모델이 답변 경로를 선택합니다.

[질문 분기](app/router.py) · [문서 검색과 답변 생성](app/rag.py) · [웹 검색](app/tools.py) · [로컬 실행](#로컬-실행)

<p align="center">
  <img src="images/main.png" width="85%" alt="AI Study Assistant의 PDF 업로드와 질문 입력 화면">
</p>

## 질문에 따라 어떤 자료를 찾나요?

| 질문 예시 | 의도한 처리 경로 |
| --- | --- |
| “올린 강의 자료에서 과적합을 어떻게 설명했어?” | PDF에서 질문과 가까운 문단을 최대 3개 검색해 답변의 문맥으로 사용합니다. |
| “이번 주에 발표된 AI 모델에는 어떤 게 있어?” | 질문을 OpenAI 웹 검색 도구에 전달합니다. |
| PDF를 올리기 전의 질문 | 라우터에 웹 검색을 선택하도록 지시합니다. 업로드하지 않은 파일의 내용은 확인할 수 없습니다. |

[PDF 로더](app/pdf_loader.py)가 페이지별 텍스트를 최대 500자 단위로 나눕니다. 문단 경계에서 문맥이 끊기는 문제를 줄이기 위해 겹침 크기를 100자로 설정했습니다. [Chroma 검색기](app/vector_store.py)가 찾은 문단을 질문과 함께 모델에 전달합니다.

<p align="center">
  <img src="images/pdf/02_rag_answer_1.png" width="48%" alt="문서 질문에 대한 핵심 요약">
  <img src="images/pdf/02_rag_answer_2.png" width="48%" alt="관련 내용을 풀어 쓴 상세 답변">
</p>

## 같은 PDF를 다시 올리면 무엇을 재사용하나요?

파일명이 같아도 내용이 다를 수 있어 [파일 바이트의 SHA-256](app/utils.py)을 캐시 키로 사용합니다. 매번 PDF를 업로드할 때 앱은 먼저 해시를 계산합니다.

| 상황 | 처리 방식 |
| --- | --- |
| 같은 세션에서 같은 파일을 다시 선택 | [세션에 저장된 RAG 체인](app/app.py)을 바로 반환합니다. PDF 파싱과 검색기 생성을 건너뜁니다. |
| 새 세션에서 이전 파일을 선택 | 텍스트를 다시 추출하고 분할합니다. 해당 해시의 [Chroma 인덱스](app/vector_store.py)가 있으면 기존 문서 임베딩을 재사용합니다. |
| 처음 보는 파일 | 문단별 임베딩을 생성해 별도 디렉터리에 저장합니다. |

캐시는 문서 처리에 쓰입니다. 새 질문에 대한 분류와 답변 생성에는 API 호출이 발생합니다.

<p align="center">
  <img src="images/pdf/01_pdf_upload.png" width="31%" alt="PDF 첫 업로드">
  <img src="images/pdf/03_same_pdf_cache.png" width="31%" alt="같은 PDF의 캐시 재사용">
  <img src="images/pdf/04_new_pdf_embedding.png" width="31%" alt="새 PDF의 임베딩 생성">
</p>

## 스캔본에서 발생한 오류

이미지로만 구성된 PDF에서 텍스트가 추출되지 않으면 빈 목록이 임베딩 단계로 전달됐습니다. 현재는 공백을 제외한 문단이 하나도 없으면 처리를 중단하고 스캔본은 지원하지 않는다고 안내합니다.

<p align="center">
  <img src="images/pdf/05_image_pdf_error.png" width="48%" alt="변경 전 빈 임베딩 입력 오류">
  <img src="images/pdf/06_image_pdf_error_message.png" width="48%" alt="변경 후 이미지 PDF 지원 범위를 안내하는 메시지">
</p>

## 로컬 실행

Python이 설치된 환경에서 저장소 루트를 열고 가상환경을 준비합니다. 아래 명령은 Windows PowerShell 기준입니다.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

저장소 루트의 로컬 `.env`에 `OPENAI_API_KEY`를 설정하거나 실행 환경에 같은 이름의 환경 변수를 등록합니다. 키를 저장소에 커밋하지 마세요. 이후 다음 명령으로 시작합니다.

```powershell
.\.venv\Scripts\python.exe -m streamlit run app/app.py
```

[모델 설정](app/config.py)에서 답변과 분류는 `gpt-4o-mini`, 문서 임베딩은 `text-embedding-3-small`을 사용합니다. API 이용 시 비용이 발생할 수 있습니다.

**데이터 처리** · 질문과 처리에 필요한 문서 텍스트는 외부 API로 전송될 수 있습니다. 임시 PDF는 처리 후 삭제하지만 로컬 인덱스는 `app/data/chroma/`에 남습니다. 공개 가능한 예제 문서로 실행하세요.

## 확인한 범위와 한계

- [생성 설정 비교](docs/05_ParameterTest.md)와 [웹 검색 분기 사례](docs/06_Tool.md)를 기록했습니다. 검색 정확도나 비용 절감률은 정량 평가하지 않았습니다.
- 라우터는 질문과 PDF 사용 가능 여부만 보고 경로를 선택합니다. 실제 자료의 내용을 대조해 분류하지 않으므로 경로 선택이 틀릴 수 있습니다.
- 문서 답변에는 검색 문단의 본문만 전달합니다. 답변의 근거 페이지는 원본 PDF에서 직접 확인해야 합니다.
