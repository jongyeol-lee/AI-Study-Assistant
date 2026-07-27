# 04. LangChain

## 1. LangChain이란?

### 1.1 LangChain 소개

LangChain은 대규모 언어 모델(LLM, Large Language Model)을 활용한 애플리케이션을 효율적으로 개발하기 위한 오픈소스 프레임워크입니다.

LLM만으로도 질문과 답변은 가능하지만, 실제 서비스에서는 문서 검색(RAG), Prompt 관리, Vector Database, Tool(Function Calling), 외부 API 연동 등 다양한 기능을 함께 사용해야 합니다.

LangChain은 이러한 기능을 각각 독립적인 컴포넌트(Component)로 제공하며, 여러 컴포넌트를 하나의 처리 흐름(Chain)으로 연결하여 복잡한 AI 서비스를 쉽게 구현할 수 있도록 지원합니다.

본 프로젝트에서는 LangChain을 이용하여 PDF 기반 RAG(Retrieval-Augmented Generation) 시스템을 구현하였으며, 문서 검색부터 답변 생성까지 하나의 Workflow로 구성하였습니다.

---

## 1.2 LangChain을 선택한 이유

AI Study Assistant는 단순한 챗봇이 아니라 사용자가 업로드한 PDF를 분석하고, 문서를 기반으로 질문에 답변하는 AI 서비스입니다.

이를 구현하기 위해서는 다음과 같은 여러 과정이 필요합니다.

- PDF 문서 로드
- 문서 분할(Chunking)
- Embedding 생성
- Vector Database 저장
- 문서 검색(Retrieval)
- Prompt 구성
- GPT 응답 생성
- 결과 출력

OpenAI API만 사용하여 이러한 과정을 구현할 수도 있지만, 각 기능을 직접 연결해야 하므로 코드가 복잡해지고 유지보수가 어려워집니다.

LangChain은 이러한 기능을 모듈화된 컴포넌트로 제공하여 개발 생산성을 높이고, 코드의 재사용성과 확장성을 확보할 수 있기 때문에 본 프로젝트에 적합하다고 판단하였습니다.

---

# 2. AI Study Assistant에서 LangChain의 역할

LangChain은 프로젝트 전체의 AI 처리 과정을 연결하는 핵심 프레임워크입니다.

사용자가 PDF를 업로드하면 LangChain은 문서를 읽고, 적절한 크기로 분할한 뒤 Embedding을 생성하여 Chroma Vector Database에 저장합니다.

이후 사용자가 질문을 입력하면 Retriever가 질문과 가장 관련성이 높은 문서를 검색하고, 검색된 문서를 Prompt와 함께 ChatOpenAI에 전달하여 답변을 생성합니다.

생성된 응답은 StrOutputParser를 통해 문자열(String) 형태로 변환되어 Streamlit 화면에 출력됩니다.

즉, LangChain은 문서 처리부터 검색, Prompt 생성, 답변 출력까지 전체 RAG Workflow를 하나의 Chain으로 연결하는 역할을 수행합니다.

---

# 3. 시스템 아키텍처

AI Study Assistant는 PDF 분석 과정과 질문 처리 과정을 분리하여 구성하였습니다.

```mermaid
flowchart TD

    A[PDF Upload] --> B[PyPDFLoader]

    B --> C[RecursiveCharacterTextSplitter]

    C --> D[OpenAI Embeddings]

    D --> E[Chroma Vector DB]

    E --> F[Retriever]

    G[User Question] --> H[Router]

    H -->|PDF Question| I[RAG Chain]

    H -->|General Question| J[Web Search Tool]

    I --> K[ChatOpenAI]

    J --> K

    K --> L[StrOutputParser]

    L --> M[Streamlit]
```

PDF 업로드 시에는 문서를 분석하여 Vector Database를 생성하고, 질문이 입력되면 Router가 질문 유형을 판단하여 RAG 또는 Web Search Tool을 선택합니다.

선택된 결과는 ChatOpenAI를 통해 답변이 생성되며, StrOutputParser를 거쳐 Streamlit 화면에 출력됩니다.

---

# 4. 프로젝트에서 사용한 LangChain 주요 컴포넌트

프로젝트에서 사용한 주요 LangChain 컴포넌트는 다음과 같습니다.

| 컴포넌트 | 역할 |
|----------|------|
| **PyPDFLoader** | PDF 문서를 LangChain Document 객체로 변환 |
| **RecursiveCharacterTextSplitter** | 문서를 일정한 크기의 Chunk로 분할 |
| **OpenAIEmbeddings** | 문서를 벡터(Vector)로 변환 |
| **Chroma** | Embedding 저장 및 검색 |
| **Retriever** | 질문과 가장 유사한 문서 검색 |
| **ChatPromptTemplate** | Prompt 생성 |
| **ChatOpenAI** | GPT 모델을 이용한 답변 생성 |
| **StrOutputParser** | AIMessage를 문자열(String)로 변환 |

각 컴포넌트는 하나의 역할만 수행하도록 설계하여 유지보수성과 확장성을 높였습니다.

---

# 5. PDF 처리 과정

## 5.1 PDF 로드

사용자가 업로드한 PDF는 LangChain의 `PyPDFLoader`를 이용하여 Document 객체로 변환합니다.

Document 객체에는 페이지 정보와 본문 내용이 함께 저장되며, 이후 Text Splitter가 이를 처리합니다.

---

## 5.2 문서 분할(Chunking)

하나의 PDF를 그대로 Embedding하면 토큰 수가 너무 많아지고 검색 효율도 낮아집니다.

이를 해결하기 위해 `RecursiveCharacterTextSplitter`를 사용하여 문서를 여러 개의 Chunk로 분할하였습니다.

프로젝트에서는 다음과 같은 설정을 적용하였습니다.

| 설정 | 값 |
|------|----|
| Chunk Size | 500 |
| Chunk Overlap | 100 |

Chunk Size는 하나의 Chunk에 포함되는 최대 문자 수를 의미하며, Chunk Overlap은 이전 Chunk와 중복되는 문자 수를 의미합니다.

Overlap을 적용하면 문장이 중간에서 끊기더라도 의미가 유지되므로 검색 정확도를 높일 수 있습니다.

---

## 5.3 Embedding 생성

분할된 Chunk는 `OpenAIEmbeddings`를 이용하여 Vector 형태로 변환됩니다.

Embedding은 문장의 의미를 숫자(Vector)로 표현한 것으로, 의미가 비슷한 문장일수록 가까운 위치에 저장됩니다.

생성된 Embedding은 Chroma Vector Database에 저장되어 이후 Retriever가 검색에 활용합니다.

---

## 5.4 Vector Database 생성

Embedding이 완료되면 Chroma Vector Database를 생성합니다.

Vector Database는 단순한 텍스트 저장소가 아니라 의미 기반 검색(Semantic Search)을 수행하기 위한 데이터베이스입니다.

사용자의 질문이 입력되면 Retriever는 Chroma에서 가장 유사한 Chunk를 검색하여 GPT에게 전달합니다.

---

---

# 6. RAG(Retrieval-Augmented Generation)

## 6.1 RAG란?

RAG(Retrieval-Augmented Generation)는 검색(Retrieval)과 생성(Generation)을 결합한 AI 기술입니다.

기존 LLM은 학습된 데이터만을 기반으로 답변을 생성하기 때문에 사용자가 업로드한 문서나 최신 정보를 반영하기 어렵습니다.

RAG는 질문과 가장 관련성이 높은 문서를 먼저 검색한 후, 검색된 문서를 함께 LLM에 전달하여 보다 정확한 답변을 생성하는 방식입니다.

AI Study Assistant에서는 사용자가 업로드한 PDF를 기반으로 RAG를 수행하며, 검색된 문서를 근거(Context)로 활용하여 답변을 생성하도록 구현하였습니다.

---

## 6.2 RAG를 적용한 이유

본 프로젝트의 목표는 PDF 내용을 기반으로 정확한 답변을 제공하는 것입니다.

만약 GPT에게 질문만 전달하면 모델이 학습된 일반 지식을 기반으로 답변하기 때문에 PDF 내용과 다른 답변을 생성할 가능성이 있습니다.

이를 해결하기 위해 RAG를 적용하여 검색된 PDF 내용을 함께 전달하도록 구성하였습니다.

이러한 구조를 통해 답변의 정확도와 신뢰성을 높일 수 있었습니다.

---

# 7. RAG Workflow

AI Study Assistant의 RAG 처리 과정은 다음과 같습니다.

```mermaid
flowchart LR

A[User Question]

B[Retriever]

C[Relevant Documents]

D[ChatPromptTemplate]

E[ChatOpenAI]

F[StrOutputParser]

G[Final Answer]

A --> B

B --> C

C --> D

A --> D

D --> E

E --> F

F --> G
```

사용자가 질문을 입력하면 Retriever가 가장 관련성이 높은 문서를 검색합니다.

검색된 문서는 Prompt와 함께 ChatOpenAI에 전달되며, 최종적으로 StrOutputParser를 통해 문자열 형태의 답변이 생성됩니다.

---

# 8. RAG Chain 구성

## 8.1 Chain 구성

본 프로젝트에서는 LangChain Expression Language(LCEL)를 이용하여 RAG Chain을 구성하였습니다.

Chain은 여러 개의 LangChain 컴포넌트를 하나의 Pipeline으로 연결하여 질문이 입력될 때마다 동일한 처리 과정을 수행하도록 설계하였습니다.

전체 흐름은 다음과 같습니다.

```text
Question

↓

Retriever

↓

Context

↓

Prompt

↓

ChatOpenAI

↓

StrOutputParser

↓

Answer
```

각 단계는 독립적인 역할을 수행하며 파이프라인 형태로 연결되어 유지보수가 쉽도록 구현하였습니다.

---

## 8.2 RAG Chain 구성 요소

RAG Chain은 크게 다음 다섯 단계로 구성됩니다.

| 단계 | 역할 |
|------|------|
| Retriever | 관련 문서 검색 |
| Context 생성 | 검색 결과를 하나의 문자열로 변환 |
| Prompt | System Prompt와 질문 구성 |
| ChatOpenAI | GPT 답변 생성 |
| StrOutputParser | 문자열 변환 |

이러한 구조를 통해 질문이 입력되면 항상 동일한 Workflow로 처리되도록 구현하였습니다.

---

# 9. LangChain Expression Language (LCEL)

## 9.1 LCEL이란?

LCEL(LangChain Expression Language)은 LangChain 컴포넌트를 하나의 처리 흐름으로 연결하기 위한 표현 방식입니다.

각 컴포넌트를 파이프(`|`) 연산자로 연결하여 하나의 Pipeline처럼 구성할 수 있으며, 코드의 가독성과 유지보수성을 크게 향상시킵니다.

AI Study Assistant에서는 Retriever, Prompt, ChatOpenAI, Output Parser를 하나의 Chain으로 연결하기 위해 LCEL을 사용하였습니다.

---

## 9.2 LCEL 구조

```mermaid
flowchart LR

A[Retriever]

B[Context]

C[Prompt]

D[ChatOpenAI]

E[StrOutputParser]

F[Answer]

A --> B

B --> C

C --> D

D --> E

E --> F
```

각 컴포넌트는 독립적으로 동작하지만 LCEL을 통해 하나의 자연스러운 Workflow를 구성합니다.

---

# 10. RunnablePassthrough

## 10.1 RunnablePassthrough의 역할

Retriever는 질문을 이용하여 관련 문서를 검색합니다.

동시에 동일한 질문은 Prompt에도 전달되어야 합니다.

이를 위해 LangChain의 `RunnablePassthrough()`를 사용하였습니다.

RunnablePassthrough는 입력값을 변경하지 않고 다음 단계로 그대로 전달하는 역할을 수행합니다.

---

## 10.2 처리 과정

```mermaid
flowchart LR

A[User Question]

A --> B[Retriever]

A --> C[Prompt]

B --> D[Retrieved Context]

D --> C

C --> E[ChatOpenAI]
```

질문은 Retriever와 Prompt에서 동시에 사용되며, 검색된 Context가 Prompt에 함께 전달됩니다.

---

# 11. ChatPromptTemplate

Prompt는 모델의 답변 품질을 결정하는 가장 중요한 요소 중 하나입니다.

본 프로젝트에서는 ChatPromptTemplate을 이용하여 System Prompt와 사용자 질문을 하나의 Prompt로 구성하였습니다.

Prompt는 다음과 같은 정보를 포함합니다.

- AI의 역할(Role)
- 답변 규칙(Rules)
- 검색된 Context
- 사용자 질문

이러한 Prompt 구조를 사용함으로써 GPT가 검색된 PDF 내용을 적극적으로 활용하여 일관된 답변을 생성하도록 구성하였습니다.

---

## 11.1 Prompt 구성 과정

```mermaid
flowchart TD

A[System Prompt]

B[Retrieved Context]

C[User Question]

D[ChatPromptTemplate]

A --> D

B --> D

C --> D
```

---

# 12. StrOutputParser

ChatOpenAI의 응답은 AIMessage 객체 형태로 반환됩니다.

하지만 Streamlit에서는 문자열(String)을 출력하는 것이 더 적합합니다.

따라서 LangChain의 `StrOutputParser`를 사용하여 AIMessage 객체를 문자열 형태로 변환하였습니다.

---

## 12.1 Output 처리 과정

```mermaid
flowchart LR

A[ChatOpenAI]

B[AIMessage]

C[StrOutputParser]

D[String]

E[Streamlit]

A --> B

B --> C

C --> D

D --> E
```

Output Parser를 적용함으로써 별도의 후처리 없이 Streamlit에서 바로 응답을 출력할 수 있도록 구현하였습니다.

---

---

# 13. Vector Store 설계

## 13.1 Chroma Vector Database

AI Study Assistant에서는 PDF를 검색하기 위한 Vector Database로 **Chroma**를 사용하였습니다.

Chroma는 Embedding된 문서를 저장하고, 질문과 가장 의미적으로 유사한 문서를 빠르게 검색할 수 있는 Vector Database입니다.

PDF가 업로드되면 각 Chunk는 OpenAI Embeddings를 통해 Vector로 변환되고, Chroma에 저장됩니다.

이후 사용자가 질문을 입력하면 Retriever가 Chroma에서 가장 관련성이 높은 Chunk를 검색하여 GPT에게 전달합니다.

```mermaid
flowchart LR

A[PDF]

B[Chunk]

C[Embedding]

D[Chroma Vector DB]

E[Retriever]

A --> B

B --> C

C --> D

D --> E
```

---

## 13.2 Retriever

Retriever는 Vector Database에서 질문과 가장 의미적으로 유사한 문서를 검색하는 역할을 수행합니다.

본 프로젝트에서는 **Top-K 검색(k=3)** 을 사용하여 가장 관련성이 높은 세 개의 Chunk를 검색하도록 설정하였습니다.

검색된 문서는 Context로 변환되어 Prompt에 함께 전달됩니다.

Retriever를 이용함으로써 GPT는 전체 PDF를 읽는 것이 아니라 질문과 관련된 문서만 참고하여 답변을 생성할 수 있습니다.

---

# 14. 성능 최적화

PDF 기반 RAG 시스템에서는 Embedding 생성 과정이 가장 많은 시간이 소요됩니다.

동일한 PDF를 반복해서 업로드할 경우에도 Embedding을 다시 생성하면 응답 속도가 느려지고 OpenAI API 호출 비용이 증가합니다.

이를 해결하기 위해 AI Study Assistant에서는 두 가지 Cache 구조를 적용하였습니다.

- SHA-256 Hash 기반 Chroma Cache
- Streamlit Session Cache

---

## 14.1 SHA-256 Hash 기반 Chroma Cache

PDF가 업로드되면 먼저 파일의 SHA-256 Hash를 계산합니다.

생성된 Hash를 이용하여 동일한 PDF의 Vector Database가 존재하는지 확인합니다.

이미 존재하는 경우에는 기존 Chroma Database를 재사용하고, 존재하지 않는 경우에만 새로운 Embedding과 Vector Database를 생성합니다.

```mermaid
flowchart TD

A[PDF Upload]

B[SHA-256 Hash]

C{Vector DB Exists?}

D[Reuse Chroma DB]

E[Create Embeddings]

F[Create Chroma DB]

G[Retriever]

A --> B

B --> C

C -->|Yes| D

C -->|No| E

E --> F

D --> G

F --> G
```

### 적용 효과

- 동일한 PDF의 Embedding 재생성 방지
- 문서 분석 시간 단축
- OpenAI API 호출 비용 절감
- 사용자 경험 향상

---

## 14.2 Streamlit Session Cache

페이지를 새로 고치지 않은 상태에서 동일한 PDF를 여러 번 질문하는 경우에는 RAG Chain을 다시 생성할 필요가 없습니다.

이를 위해 `st.session_state`를 이용하여 생성된 Chain을 메모리에 저장하도록 구현하였습니다.

Hash를 Key로 사용하여 동일한 PDF에 대해서는 기존 Chain을 재사용하도록 구성하였습니다.

```mermaid
flowchart TD

A[PDF Upload]

B[SHA-256 Hash]

C{Chain Exists?}

D[Reuse RAG Chain]

E[Create New RAG Chain]

A --> B

B --> C

C -->|Yes| D

C -->|No| E
```

### 적용 효과

- Chain 재생성 방지
- 응답 속도 향상
- 불필요한 객체 생성 감소

---

# 15. Router 설계

AI Study Assistant는 모든 질문을 RAG로 처리하지 않습니다.

질문의 종류를 먼저 분석한 후 가장 적합한 처리 방식을 선택하도록 Router를 구현하였습니다.

Router는 질문을 다음 두 가지 유형으로 분류합니다.

- PDF 기반 질문
- 일반 질문 또는 최신 정보 질문

```mermaid
flowchart TD

A[User Question]

B{Router}

C[RAG]

D[Web Search Tool]

E[Final Answer]

A --> B

B -->|PDF| C

B -->|General| D

C --> E

D --> E
```

이러한 구조를 통해 질문 유형에 따라 적절한 답변 방식을 선택할 수 있도록 설계하였습니다.

---

# 16. Web Search Tool(Function Calling)

PDF에는 최신 정보가 포함되어 있지 않기 때문에 모든 질문을 RAG만으로 처리하기에는 한계가 있습니다.

이를 보완하기 위해 OpenAI의 **Web Search Tool(Function Calling)** 을 적용하였습니다.

Router가 일반 질문으로 판단하면 Web Search Tool을 호출하여 인터넷 검색 결과를 기반으로 답변을 생성합니다.

```mermaid
flowchart LR

A[User Question]

B[Router]

C[Web Search Tool]

D[Internet Search]

E[ChatOpenAI]

F[Final Answer]

A --> B

B --> C

C --> D

D --> E

E --> F
```

### 적용 효과

- 최신 정보 제공
- PDF 외부 정보 활용
- 일반 질문 대응
- AI Assistant 활용 범위 확대

---

# 17. 전체 Workflow

AI Study Assistant의 전체 처리 과정은 다음과 같습니다.

```mermaid
flowchart TD

A[PDF Upload]

B[PyPDFLoader]

C[Text Splitter]

D[OpenAI Embeddings]

E[Chroma DB]

F[Retriever]

G[User Question]

H{Router}

I[RAG Chain]

J[Web Search Tool]

K[ChatOpenAI]

L[StrOutputParser]

M[Streamlit]

A --> B

B --> C

C --> D

D --> E

E --> F

G --> H

H -->|PDF| I

H -->|General| J

F --> I

I --> K

J --> K

K --> L

L --> M
```

위 Workflow를 통해 PDF 업로드부터 질문 처리, 답변 생성까지 하나의 자연스러운 AI 처리 과정을 구성하였습니다.

---

# 18. LangChain을 적용한 장점

LangChain을 적용함으로써 다음과 같은 장점을 얻을 수 있었습니다.

- PDF 분석부터 답변 생성까지 하나의 Chain으로 구성
- Retriever와 Prompt를 손쉽게 연결
- Chroma와 Embedding 연동 지원
- Router를 통한 질문 분기 처리
- Web Search Tool(Function Calling) 확장
- 컴포넌트 기반 구조로 유지보수성 향상
- 새로운 Tool 및 LLM 추가가 용이한 확장성 확보

---

# 19. 향후 확장 계획

현재 AI Study Assistant는 PDF 기반 RAG와 Web Search Tool을 지원합니다.

향후에는 다음과 같은 기능을 추가하여 더욱 다양한 학습 환경을 제공할 계획입니다.

- DOCX, PPTX, TXT 등 다양한 문서 형식 지원
- Multi PDF 검색
- Conversation Memory
- 다양한 Tool(Function Calling) 추가
- Agent 기반 자동 작업
- Hybrid Search(BM25 + Vector Search)
- 이미지 기반 OCR 문서 분석

---

# 20. 결론

LangChain은 AI Study Assistant의 핵심 프레임워크로서 PDF 분석, 문서 검색, Prompt 구성, 답변 생성, Tool 연동까지 전체 AI 처리 과정을 하나의 Workflow로 연결하는 역할을 수행하였습니다.

특히 RAG, Chroma Vector Database, SHA-256 Hash Cache, Streamlit Session Cache, Router, Web Search Tool(Function Calling)을 함께 적용하여 단순한 PDF 질의응답 시스템을 넘어 실제 활용 가능한 AI 학습 보조 서비스로 구현하였습니다.

또한 LangChain의 모듈화된 구조를 활용하여 유지보수성과 확장성을 확보하였으며, 향후 새로운 기능을 추가하더라도 기존 구조를 크게 변경하지 않고 확장할 수 있도록 설계하였습니다.