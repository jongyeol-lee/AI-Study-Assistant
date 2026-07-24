# LangChain 설계

## 1. LangChain이란?

LangChain은 대규모 언어 모델(LLM)을 활용한 AI 애플리케이션을 보다 쉽게 개발할 수 있도록 지원하는 프레임워크입니다.

OpenAI API와 같은 언어 모델을 다양한 데이터(PDF, 문서, 웹 검색 등)와 연결하여 보다 정확하고 실용적인 AI 서비스를 구현할 수 있습니다.

본 프로젝트에서는 PDF 문서를 기반으로 질문에 답변하는 RAG(Retrieval-Augmented Generation) 시스템을 구현하기 위해 LangChain을 사용하였습니다.

---

## 2. LangChain을 사용하는 이유

본 프로젝트는 사용자가 업로드한 PDF 문서를 기반으로 질문에 답변하는 AI 학습 도우미를 목표로 합니다.

OpenAI Embeddings 모델을 이용하여 문서를 벡터(Vector)로 변환한 뒤
Vector Database에 저장하고, 사용자의 질문과 가장 관련성이 높은 내용을 검색하는 과정이 필요합니다.

LangChain은 이러한 과정을 하나의 흐름으로 구성할 수 있도록 다양한 기능을 제공하므로 개발 효율성과 유지보수성을 높일 수 있고, 여러 AI 컴포넌트를 쉽게 연결할 수 있습니다.

---

## 3. 프로젝트에서의 역할

본 프로젝트에서 LangChain은 다음과 같은 역할을 수행합니다.

- PDF 문서를 불러온다.
- 문서를 일정한 크기로 분할한다.
- 문서를 OpenAI Embeddings 모델을 이용하여 벡터(Vector)로 변환한다.
- Chroma Vector Database에 저장한다.
- Retriever를 이용하여 사용자의 질문과 가장 관련성이 높은 문서를 검색한다.
- 검색된 내용을 Prompt와 함께 OpenAI GPT에 전달하여 최종 답변을 생성한다.

---

## 4. RAG 처리 과정

본 프로젝트는 RAG(Retrieval-Augmented Generation) 방식을 사용하여 사용자가 업로드한 PDF 문서를 기반으로 답변을 생성합니다.

RAG 처리 과정은 다음과 같습니다.

1. 사용자가 PDF 파일을 업로드한다.
2. LangChain의 Document Loader가 PDF 문서를 읽어온다.
3. Text Splitter를 사용하여 긴 문서를 일정한 크기의 청크(Chunk)로 분할한다.
4. OpenAI Embeddings 모델을 이용하여 각 청크를 벡터(Vector)로 변환한다.
5. 생성된 벡터를 Chroma Vector Database에 저장한다.
6. 사용자가 질문을 입력하면 질문도 동일한 방식으로 벡터로 변환한다.
7. Retriever가 질문과 가장 유사한 문서를 Chroma에서 검색한다.
8. 검색된 문서와 사용자의 질문을 함께 Prompt Template에 전달한다.
9. OpenAI GPT가 검색된 문서를 참고하여 최종 답변을 생성한다.

---

## 5. 사용한 주요 컴포넌트

본 프로젝트에서 사용한 LangChain 주요 컴포넌트는 다음과 같습니다.

| 컴포넌트 | 역할 |
|----------|------|
| Document Loader | PDF 문서를 불러온다. |
| Text Splitter | 긴 문서를 일정한 크기로 분할한다. |
| OpenAI Embeddings | 문서를 벡터로 변환한다. |
| Chroma | 벡터를 저장하고 검색한다. |
| Retriever | 질문과 가장 유사한 문서를 검색한다. |
| Prompt Template | 검색된 문서와 질문을 하나의 Prompt로 구성한다. |
| ChatOpenAI | 최종 답변을 생성한다. |

---

## 6. LangChain을 사용한 장점

LangChain을 사용함으로써 문서 처리, 임베딩 생성, Vector Database 저장 및 검색 과정을 하나의 흐름으로 구성할 수 있었습니다.

또한 다양한 컴포넌트를 조합하여 유지보수가 쉬운 구조를 만들 수 있었으며, 향후 새로운 기능을 추가하거나 다른 Vector Database로 변경하는 것도 비교적 용이합니다.

이를 통해 보다 정확하고 효율적인 문서 기반 AI 서비스를 구현할 수 있었습니다.

---

## 7. 향후 확장 계획

향후에는 LangChain을 기반으로 다음과 같은 기능을 추가할 계획입니다.

- 다양한 문서 형식(PDF, Word, TXT) 지원
- 여러 문서를 동시에 검색하는 기능
- Function Calling을 활용한 최신 AI 뉴스 검색
- 사용자별 대화 기록 관리
- React와 FastAPI를 연동한 웹 서비스 구축

이를 통해 단순한 PDF 요약 서비스를 넘어 AI 기반 학습 플랫폼으로 확장할 계획입니다.

---

## 프로젝트 구조

사용자

↓

PDF Upload

↓

Document Loader

↓

Text Splitter

↓

OpenAI Embeddings

↓

Chroma

↓

Retriever

↓

Prompt

↓

OpenAI GPT

↓

답변

위와 같은 흐름을 통해 사용자가 업로드한 PDF를 기반으로
관련 문서를 검색하고,
검색 결과를 참고하여 OpenAI GPT가
정확한 답변을 생성합니다.