# 06. Tool(Function Calling)

## 1. 개요

AI Study Assistant는 업로드한 PDF 문서를 기반으로 답변을 생성하는 RAG(Retrieval-Augmented Generation) 기능과 함께 OpenAI의 **Web Search Tool(Function Calling)** 을 활용하여 최신 정보를 제공하도록 구현했습니다.

기존의 RAG는 PDF 문서에 포함된 정보만 검색할 수 있기 때문에 최신 뉴스, 최근 기술 동향, 새로운 AI 모델과 같이 실시간으로 변화하는 정보는 제공하기 어렵습니다.

이를 해결하기 위해 사용자의 질문을 먼저 분석한 후 질문의 성격에 따라 **RAG** 또는 **Web Search Tool**을 선택하도록 구현했습니다.

이를 통해 문서 기반 질의응답과 최신 정보 검색을 하나의 서비스에서 제공하는 **Hybrid AI Assistant**를 구현했습니다.

---

## 2. 구현 목적

Tool(Function Calling)을 적용한 목적은 다음과 같습니다.

- PDF 문서에 없는 최신 정보를 제공
- 실시간 뉴스 및 최신 기술 동향 검색
- RAG의 한계를 보완
- 질문 유형에 따라 적절한 기능 자동 선택
- 보다 활용도 높은 AI Assistant 구현

---

## 3. 전체 동작 구조

AI Study Assistant는 모든 질문을 동일한 방식으로 처리하지 않습니다.

먼저 Router가 질문을 분석한 후 질문의 종류에 따라 RAG 또는 Web Search Tool을 선택합니다.

- PDF 내용 관련 질문 → **RAG**
- 최신 정보 및 웹 검색이 필요한 질문 → **Web Search Tool**

```text
                 사용자 질문
                      │
                      ▼
              Router (LangChain)
                      │
         ┌────────────┴────────────┐
         │                         │
         ▼                         ▼
      PDF 관련 질문          최신 정보 질문
         │                         │
         ▼                         ▼
      RAG Pipeline         OpenAI Web Search
         │                         │
         └────────────┬────────────┘
                      ▼
                 최종 응답 생성
```

위 구조를 통해 질문의 성격에 맞는 처리 방식을 자동으로 선택하여 보다 정확한 답변을 제공합니다.

---

# 4. Router 구현

사용자의 질문이 들어오면 가장 먼저 **Router**가 질문의 내용을 분석합니다.

Router는 PDF 업로드 여부와 사용자의 질문을 함께 입력받아 **RAG** 또는 **WEB** 중 하나를 반환하도록 구현했습니다.

### Router 동작 기준

|조건|처리 방식|
|---|---|
|PDF 업로드 + PDF 관련 질문|RAG|
|최신 뉴스, 실시간 정보|WEB|
|PDF 미업로드|WEB|

이를 통해 문서 검색이 필요한 질문과 최신 정보 검색이 필요한 질문을 자동으로 구분할 수 있습니다.

---

## 5. Router Prompt

Router는 LangChain의 **ChatPromptTemplate**을 사용하여 구현했습니다.

System Prompt에서는 Router가 반드시 **RAG** 또는 **WEB** 중 하나만 출력하도록 제한하였습니다.

```python
ROUTER_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
당신은 AI Study Assistant의 Router입니다.

사용자의 질문과 PDF 업로드 여부를 함께 보고
RAG 또는 WEB 중 하나를 선택하세요.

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

WEB

설명하지 마세요.

반드시 아래 둘 중 하나만 출력하세요.

RAG
WEB
"""
        ),
        (
            "human",
            """
PDF 업로드 여부

{has_pdf}

질문

{question}
"""
        ),
    ]
)
```

Router Prompt를 통해 LLM이 불필요한 설명을 생성하지 않고 **RAG** 또는 **WEB**만 반환하도록 설계했습니다.

---

## 6. Router Chain

Router는 LangChain Expression Language(LCEL)를 이용하여 Prompt → LLM → Output Parser 형태의 파이프라인으로 구성했습니다.

```python
router_chain = (
    ROUTER_PROMPT
    | get_llm(temperature=0)
    | StrOutputParser()
)
```

### 구성 요소

|구성 요소|설명|
|---|---|
|ChatPromptTemplate|Router Prompt 생성|
|get_llm()|LLM 호출|
|temperature=0|항상 동일한 결과를 반환하도록 설정|
|StrOutputParser|LLM 출력을 문자열로 변환|

Temperature를 **0**으로 설정하여 동일한 질문에 대해 항상 동일한 라우팅 결과를 반환하도록 구현했습니다.

---

## 7. Router 함수

최종적으로 Router는 사용자의 질문과 PDF 업로드 여부를 전달받아 처리 방식을 결정합니다.

```python
def route_question(
    question: str,
    has_pdf: bool,
) -> str:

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
```

LLM의 응답을 정리한 후 결과가 **RAG** 또는 **WEB**이 아닌 경우에는 기본적으로 **RAG**를 반환하도록 구현하여 안정성을 높였습니다.

이 Router를 통해 AI Study Assistant는 질문의 종류를 자동으로 판단하고 적절한 기능을 선택할 수 있습니다.

---

# 8. Web Search Tool 구현

Router가 최신 정보가 필요한 질문이라고 판단하면 OpenAI의 **Web Search Tool(Function Calling)** 을 호출하여 인터넷에서 최신 정보를 검색합니다.

이번 프로젝트에서는 OpenAI Responses API에서 제공하는 **web_search_preview** Tool을 사용하여 구현했습니다.

별도의 뉴스 API나 검색 API를 직접 구현하지 않고도 최신 정보를 검색할 수 있으며, OpenAI 모델과 자연스럽게 연동되는 장점이 있습니다.

---

## 9. Web Search Tool 정의

먼저 사용할 Tool을 정의합니다.

```python
WEB_SEARCH_TOOL = {
    "type": "web_search_preview"
}

TOOLS = [
    WEB_SEARCH_TOOL,
]
```

### 코드 설명

|구성 요소|설명|
|---|---|
|WEB_SEARCH_TOOL|OpenAI Web Search Tool 정의|
|TOOLS|사용 가능한 Tool 목록|

현재 프로젝트에서는 하나의 Tool만 사용하지만, 향후 계산기, 날씨 API, 뉴스 API 등 다양한 Tool을 추가할 수 있도록 리스트 형태로 구성했습니다.

---

## 10. OpenAI Client 생성

Web Search Tool을 사용하기 위해 OpenAI Client를 생성합니다.

```python
client = get_openai_client()
```

OpenAI Client는 `config.py`에서 생성하며, API Key와 모델 정보를 공통으로 관리하도록 구현했습니다.

이를 통해 프로젝트 전체에서 동일한 설정을 사용할 수 있도록 구성했습니다.

---

## 11. Web Search 함수 구현

최신 정보를 검색하는 기능은 `web_search()` 함수에서 수행합니다.

```python
def web_search(query: str) -> str:
    """
    사용자의 질문을 OpenAI Web Search Tool로 검색하여
    최신 정보를 반환한다.
    """

    try:
        response = client.responses.create(
            model=MODEL_NAME,
            input=query,
            tools=TOOLS,
            tool_choice="required"
        )

        return response.output_text

    except Exception as e:
        raise RuntimeError(
            f"Web Search 실행 중 오류가 발생했습니다.\n{e}"
        )
```

---

## 12. 코드 설명

### (1) model

```python
model=MODEL_NAME
```

config.py에서 관리하는 모델을 사용하도록 구현했습니다.

모델을 변경해야 하는 경우 config.py만 수정하면 프로젝트 전체에 동일하게 적용됩니다.

---

### (2) input

```python
input=query
```

사용자가 입력한 질문을 그대로 OpenAI Responses API에 전달합니다.

예를 들어,

```
오늘 OpenAI 관련 최신 뉴스를 알려줘.
```

라는 질문이 그대로 Web Search Tool에 전달됩니다.

---

### (3) tools

```python
tools=TOOLS
```

Responses API에서 사용할 Tool 목록입니다.

현재 프로젝트에서는 Web Search Tool 하나만 등록되어 있습니다.

---

### (4) tool_choice

```python
tool_choice="required"
```

최신 정보가 필요한 질문에서는 반드시 Web Search Tool을 사용하도록 지정했습니다.

이를 통해 LLM이 자체 지식만으로 답변하는 것이 아니라 최신 웹 정보를 기반으로 응답하도록 구현했습니다.

---

### (5) response.output_text

```python
return response.output_text
```

Web Search Tool의 검색 결과를 문자열 형태로 반환합니다.

반환된 결과는 Streamlit 화면에 출력되어 사용자에게 제공됩니다.

---

## 13. 예외 처리

Web Search 실행 중 오류가 발생하는 경우를 대비하여 예외 처리를 추가했습니다.

```python
except Exception as e:
    raise RuntimeError(
        f"Web Search 실행 중 오류가 발생했습니다.\n{e}"
    )
```

이를 통해 API 오류나 네트워크 문제 발생 시 프로그램이 비정상적으로 종료되는 것을 방지하고, 오류 내용을 사용자에게 전달할 수 있도록 구현했습니다.

---

## 14. Tool 호출 흐름

Web Search Tool은 다음과 같은 순서로 동작합니다.

```text
사용자 질문 입력
        │
        ▼
Router가 질문 분석
        │
        ▼
WEB 선택
        │
        ▼
OpenAI Responses API 호출
        │
        ▼
Web Search Tool 실행
        │
        ▼
최신 정보 검색
        │
        ▼
검색 결과 반환
        │
        ▼
최종 응답 생성
```

이 과정을 통해 최신 정보가 필요한 질문에 대해 실시간 검색 결과를 기반으로 답변을 생성할 수 있도록 구현했습니다.

---

# 15. 실행 화면

아래는 사용자가 최신 OpenAI 관련 뉴스를 질문했을 때 Web Search Tool이 실행된 화면입니다.

<p align="center">
    <img src="../images/tool/web_search_tool.png" width="90%">
</p>

<p align="center">
<b>그림 6-1. OpenAI Web Search Tool(Function Calling) 실행 화면</b>
</p>

사용자는 **"오늘 OpenAI 관련 최신 뉴스를 알려줘."** 라고 질문하였으며, Router는 해당 질문을 최신 정보가 필요한 질문으로 판단하여 OpenAI Web Search Tool을 호출했습니다.

검색 결과를 기반으로 OpenAI의 최신 뉴스와 기능 업데이트를 사용자에게 자연스러운 문장으로 제공하는 것을 확인할 수 있습니다.

---

# 16. 실행 결과

실행 결과를 확인한 결과 다음과 같은 동작을 수행하는 것을 확인했습니다.

- 최신 정보가 필요한 질문을 정상적으로 인식
- Router가 Web Search Tool을 선택
- OpenAI Responses API 호출
- Web Search Tool을 통한 최신 정보 검색
- 검색 결과를 기반으로 자연스러운 응답 생성
- 출처(Source) 함께 제공

이를 통해 PDF 문서에 포함되지 않은 정보도 사용자에게 제공할 수 있음을 확인했습니다.

---

# 17. RAG와 Tool 비교

AI Study Assistant는 질문의 유형에 따라 RAG와 Web Search Tool을 선택하여 사용합니다.

|구분|RAG|Web Search Tool|
|---|---|---|
|검색 대상|업로드한 PDF|인터넷 최신 정보|
|사용 목적|문서 기반 질의응답|최신 정보 검색|
|실시간 정보|지원하지 않음|지원|
|응답 근거|Vector DB|Web Search 결과|
|사용 시점|PDF 관련 질문|최신 정보 질문|

두 기능을 함께 사용함으로써 문서 기반 질의응답과 최신 정보 검색을 모두 지원하는 Hybrid AI Assistant를 구현했습니다.

---

# 18. 구현 결과

이번 프로젝트에서는 OpenAI의 Function Calling 기능을 활용하여 Web Search Tool을 성공적으로 구현했습니다.

Router가 질문을 분석하여 최신 정보가 필요한 경우 Web Search Tool을 호출하고, PDF와 관련된 질문은 기존 RAG를 사용하도록 구현하여 질문 유형에 따라 적절한 기능을 자동으로 선택할 수 있도록 구성했습니다.

이를 통해 기존 RAG의 한계를 보완하고, 최신 정보까지 제공할 수 있는 AI 서비스를 구현했습니다.

---

# 19. 기대 효과

Tool(Function Calling)을 적용함으로써 다음과 같은 효과를 기대할 수 있습니다.

- PDF 문서에 없는 최신 정보 제공
- 실시간 뉴스 및 기술 동향 검색 가능
- RAG의 한계 보완
- 사용자 질문에 따른 자동 기능 선택
- 보다 자연스럽고 활용도 높은 AI Assistant 구현

또한 현재는 OpenAI Web Search Tool만 사용하고 있지만 향후 다양한 Tool을 추가하여 기능을 확장할 수 있습니다.

예를 들어 다음과 같은 기능을 추가할 수 있습니다.

- 계산기 Tool
- 날씨 API
- 지도 API
- 데이터베이스 조회
- 이메일 전송
- 일정 조회
- Python 실행 Tool

이처럼 Tool(Function Calling)은 다양한 외부 기능과 연동할 수 있어 AI Assistant의 활용 범위를 크게 확장할 수 있습니다.

---

# 20. 마무리

AI Study Assistant는 **RAG(Retrieval-Augmented Generation)** 와 **OpenAI Web Search Tool(Function Calling)** 을 함께 적용하여 문서 기반 질의응답과 최신 정보 검색을 모두 지원하는 Hybrid AI Assistant로 구현했습니다.

RAG는 업로드한 PDF 문서를 기반으로 정확한 정보를 제공하고, Web Search Tool은 최신 뉴스와 실시간 정보를 검색하여 RAG의 한계를 보완합니다.

또한 Router를 활용하여 질문의 유형을 자동으로 분석하고 적절한 기능을 선택하도록 구현함으로써 사용자가 별도의 설정 없이도 최적의 답변을 받을 수 있도록 설계했습니다.

이를 통해 LangChain, RAG, Function Calling을 하나의 서비스로 통합하여 보다 실용적이고 확장 가능한 AI Study Assistant를 구현할 수 있었습니다.