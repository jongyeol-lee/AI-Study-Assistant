# 05_ParameterTest

## 목차

1. Parameter란 무엇인가
2. 프로젝트에서 사용한 Parameter
3. Parameter 실험 목적
4. 실험 환경
5. 실험 결과
6. 결과 분석
7. 프로젝트 최종 설정
8. 결론
9. 개선 사항

---

# 1. Parameter란 무엇인가

Parameter는 LLM(Large Language Model)이 답변을 생성하는 방식을 제어하는 설정값입니다.

같은 질문을 입력하더라도 Parameter 값에 따라 답변의 길이, 표현 방식, 창의성, 안정성 등이 달라질 수 있습니다.

대표적으로 Temperature는 답변의 창의성과 다양성을 조절하며, Max Tokens는 생성 가능한 답변의 최대 길이를 제한하는 역할을 합니다.

본 프로젝트에서는 OpenAI의 **GPT-4o-mini** 모델을 사용하였으며, 실제 프로젝트에서 사용한 Parameter를 변경하면서 답변의 차이를 비교하였습니다.

---

# 2. 프로젝트에서 사용한 Parameter

AI Study Assistant에서는 다양한 Parameter 중 실제 프로젝트에서 사용한 **Temperature**와 **Max Tokens**를 대상으로 실험을 진행하였습니다.

| Parameter | 설명 | 프로젝트 설정 |
|-----------|------|--------------:|
| **Temperature** | 답변의 창의성과 다양성을 조절합니다. | **0.3** |
| **Max Tokens** | 생성 가능한 최대 토큰 수를 제한하여 답변 길이를 조절합니다. | **1000** |

프로젝트에서는 문서 기반 답변의 정확성과 안정성을 유지하기 위해 Temperature를 **0.3**, 충분한 설명을 제공하기 위해 Max Tokens를 **1000**으로 설정하였습니다.

---

# 3. Parameter 실험 목적

AI Study Assistant는 **RAG(Retrieval-Augmented Generation)** 기반 PDF 질의응답 시스템입니다.

사용자가 업로드한 PDF를 LangChain과 Chroma Vector DB를 이용하여 검색한 후, 검색된 문서를 기반으로 GPT가 답변을 생성하도록 구현하였습니다.

이번 실험에서는 동일한 PDF와 동일한 질문을 사용한 상태에서 Parameter만 변경하여 다음 내용을 확인하고자 하였습니다.

- Temperature가 답변의 표현 방식에 미치는 영향
- Max Tokens가 답변 길이에 미치는 영향
- 답변의 정확성과 안정성 비교
- 프로젝트에 적합한 Parameter 선정

실험을 통해 AI Study Assistant에 가장 적합한 Parameter를 선정하고, 프로젝트에서 최종적으로 적용할 설정값을 결정하였습니다.

---

# 4. 실험 환경

| 항목 | 내용 |
|------|------|
| 프로젝트 | AI Study Assistant |
| UI Framework | Streamlit |
| LLM | GPT-4o-mini |
| Framework | LangChain |
| Embedding Model | text-embedding-3-small |
| Vector Database | Chroma |
| Output Parser | StrOutputParser |
| 동일 PDF | 웹 데이터.pdf |
| 비교 방법 | 동일한 PDF와 동일한 질문을 사용하고 Parameter만 변경하여 비교 |
| 실험 대상 | Temperature, Max Tokens |

본 프로젝트는 사용자의 질문을 먼저 Router에서 분석한 후, 질문 유형에 따라 **RAG** 또는 **Web Search**로 분기하도록 구현하였습니다.

이번 Parameter 실험은 **Router가 RAG로 분기되는 PDF 기반 질문만 사용하였으며**, Web Search 기능은 실험 대상에서 제외하였습니다.

실험은 동일한 PDF를 업로드한 후 동일한 질문을 반복하여 수행하였으며, Parameter 외의 모든 조건은 동일하게 유지하였습니다.

## 질문 유형

### ① 요약형 질문

> 업로드한 PDF 내용을 요약해주세요.

### ② 응용형 질문

> 업로드한 PDF 내용을 바탕으로 웹 스크래핑을 진행하기 전에 반드시 확인해야 하는 사항을 단계별로 설명해주세요.

---

## RAG 동작 과정

AI Study Assistant의 RAG는 다음과 같은 순서로 동작합니다.

```text
사용자 질문
        │
        ▼
    Retriever
        │
        ▼
 format_docs()
        │
        ▼
 Prompt 생성
        │
        ▼
 GPT-4o-mini
        │
        ▼
 StrOutputParser
        │
        ▼
 최종 답변
```

Retriever가 PDF에서 관련 문서를 검색하면, 검색된 문서를 하나의 문자열(Context)로 변환하여 Prompt에 전달합니다.

이후 GPT-4o-mini가 해당 Context를 기반으로 답변을 생성하며, 마지막으로 StrOutputParser를 통해 최종 문자열 형태의 답변을 반환하도록 구현하였습니다.

---

# 5. 실험 결과

## 5.1 Temperature 실험

Temperature는 LLM이 답변을 생성할 때 창의성과 다양성을 조절하는 Parameter입니다.

본 실험에서는 **동일한 PDF**, **동일한 질문**, **동일한 RAG 환경**을 유지한 상태에서 Temperature 값만 변경하여 답변의 차이를 비교하였습니다.

실험에는 프로젝트에서 실제 사용하는 PDF를 이용하였으며, 요약형 질문과 응용형 질문을 각각 수행하여 답변의 변화를 확인하였습니다.

### Temperature 실험 결과

| Temperature | 실험 결과 |
|-------------|-----------|
| **0.0** | 핵심 내용을 중심으로 안정적이고 일관된 답변을 생성하였습니다. |
| **0.3** | 핵심 내용을 유지하면서 자연스럽고 읽기 쉬운 답변을 생성하였습니다. |
| **0.7** | 문장 표현이 조금 더 다양해졌지만 핵심 내용은 동일하게 유지되었습니다. |
| **1.0** | 문장 구성과 표현은 다양해졌지만 문서 기반 답변의 정확성에는 큰 변화가 없었습니다. |

---

## 요약형 질문 실험

질문

> 업로드한 PDF 내용을 요약해주세요.

### Temperature = 0.0

<p align="center">
<img src="../images/parameter/요약형질문 temperature 0.0.png" width="80%">
</p>

<p align="center">
<b>Temperature = 0.0</b>
</p>

Temperature를 **0.0**으로 설정하였을 때에는 PDF의 핵심 내용을 중심으로 간결하고 안정적인 답변을 생성하였습니다. 불필요한 표현 없이 중요한 내용을 중심으로 정리하는 모습을 확인할 수 있었습니다.

---

### Temperature = 1.0

<p align="center">
<img src="../images/parameter/요약형질문 temperature 1.0.png" width="80%">
</p>

<p align="center">
<b>Temperature = 1.0</b>
</p>

Temperature를 **1.0**으로 설정하였을 때에는 문장 표현이 조금 더 다양해졌으며 설명도 조금 더 자연스럽게 구성되었습니다. 하지만 핵심 내용은 Temperature 0.0과 거의 동일하게 유지되었습니다.

---

## 응용형 질문 실험

질문

> 업로드한 PDF 내용을 바탕으로 웹 스크래핑을 진행하기 전에 반드시 확인해야 하는 사항을 단계별로 설명해주세요.

### Temperature = 0.0

<p align="center">
<img src="../images/parameter/응용형질문 temperature 0.0.png" width="80%">
</p>

<p align="center">
<b>Temperature = 0.0</b>
</p>

응용형 질문에서도 Temperature를 **0.0**으로 설정하였을 때에는 단계별 내용을 명확하게 정리하여 답변을 생성하였습니다. 설명 방식은 간결하였지만 필요한 내용은 모두 포함하고 있었습니다.

---

### Temperature = 1.0

<p align="center">
<img src="../images/parameter/응용형질문 temperature 1.0.png" width="80%">
</p>

<p align="center">
<b>Temperature = 1.0</b>
</p>

Temperature를 **1.0**으로 설정하였을 때에는 설명 문장이 조금 더 자연스럽고 다양하게 표현되었습니다. 그러나 단계 구성과 핵심 내용은 Temperature 0.0과 거의 동일하였으며, 문서의 내용을 벗어나는 답변은 생성되지 않았습니다.

---

## Temperature 실험 분석

이번 실험에서는 요약형 질문과 응용형 질문을 모두 수행하여 Temperature가 답변에 미치는 영향을 비교하였습니다.

실험 결과 Temperature 값이 증가할수록 문장 표현은 조금 더 다양해졌지만, 답변의 핵심 내용과 정확성에는 큰 차이가 나타나지 않았습니다.

이는 AI Study Assistant가 **Retriever를 통해 검색한 PDF 내용을 Context로 사용하여 답변을 생성하기 때문**입니다.

실제 프로젝트에서는 Retriever가 검색한 문서를 `format_docs()`를 통해 하나의 Context로 변환한 후 Prompt에 전달하고, GPT-4o-mini가 해당 Context를 기반으로 답변을 생성하도록 구현하였습니다.

따라서 Temperature가 높아지더라도 문장 표현만 일부 달라질 뿐, 문서 기반 답변의 정확성과 핵심 내용은 대부분 동일하게 유지되는 것을 확인할 수 있었습니다.

이번 실험을 통해 **RAG 기반 시스템에서는 Temperature보다 검색된 Context가 답변 품질에 더욱 큰 영향을 준다**는 점을 확인할 수 있었습니다.

---

## 5.2 Max Tokens 실험

Max Tokens는 LLM이 생성할 수 있는 최대 토큰(Token) 수를 제한하는 Parameter입니다.

답변의 정확성을 결정하는 Parameter는 아니지만, 생성 가능한 답변의 길이와 설명의 깊이에 직접적인 영향을 줍니다.

본 프로젝트에서는 Temperature를 **0.3**으로 고정한 상태에서 Max Tokens만 변경하여 답변의 차이를 비교하였습니다.

실험은 Temperature 실험과 동일하게 **동일한 PDF**, **동일한 질문**, **동일한 RAG 환경**을 유지한 상태에서 진행하였습니다.

### Max Tokens 실험 결과

| Max Tokens | 실험 결과 |
|------------|-----------|
| **300** | 핵심 내용을 중심으로 간결한 답변을 생성하였습니다. |
| **500** | 필요한 내용을 대부분 포함하면서 적절한 길이의 답변을 생성하였습니다. |
| **1000** | 상세한 설명과 예시를 포함하여 가장 완전한 답변을 생성하였습니다. |

---

## Max Tokens 실험 화면

### Max Tokens = 300

<p align="center">
<img src="../images/parameter/tokens 300.png" width="80%">
</p>

<p align="center">
<b>Max Tokens = 300</b>
</p>

Max Tokens를 **300**으로 설정하였을 때에는 핵심 내용을 중심으로 간결한 답변을 생성하였습니다.

질문에 대한 핵심 내용은 모두 포함되었지만, 일부 세부 설명과 예시는 생략되어 비교적 짧은 답변을 확인할 수 있었습니다.

---

### Max Tokens = 500

<p align="center">
<img src="../images/parameter/tokens 500.png" width="80%">
</p>

<p align="center">
<b>Max Tokens = 500</b>
</p>

Max Tokens를 **500**으로 설정하였을 때에는 필요한 내용을 대부분 포함하면서도 적절한 길이의 답변을 생성하였습니다.

핵심 내용과 함께 추가 설명도 포함되어 사용자에게 충분한 정보를 제공하는 모습을 확인할 수 있었습니다.

---

### Max Tokens = 1000

<p align="center">
<img src="../images/parameter/tokens 1000.png" width="80%">
</p>

<p align="center">
<b>Max Tokens = 1000</b>
</p>

Max Tokens를 **1000**으로 설정하였을 때에는 가장 자세한 답변을 생성하였습니다.

핵심 내용뿐만 아니라 세부 설명과 예시까지 포함되어 가장 완성도 높은 답변을 확인할 수 있었습니다.

---

## Max Tokens 실험 분석

실험 결과 Max Tokens는 답변의 정확성보다는 **답변의 길이와 설명의 깊이**에 영향을 주는 Parameter임을 확인할 수 있었습니다.

Max Tokens를 **300**으로 설정하였을 때에는 핵심 내용만 간결하게 설명하였으며, **500**에서는 필요한 내용을 대부분 포함하는 적절한 길이의 답변을 생성하였습니다.

반면 **1000**에서는 추가적인 설명과 예시까지 포함되어 가장 풍부한 답변을 생성하였습니다.

이번 프로젝트는 PDF의 내용을 기반으로 답변을 생성하는 RAG 시스템이기 때문에, Max Tokens를 증가시키더라도 새로운 정보를 생성하는 것이 아니라 **검색된 Context를 더욱 자세하게 설명하는 형태**로 답변이 확장되는 것을 확인할 수 있었습니다.

---

# 6. 결과 분석

## Temperature 분석

Temperature 실험에서는 요약형 질문과 응용형 질문 모두에서 비슷한 결과를 확인할 수 있었습니다.

Temperature 값을 변경하더라도 답변의 핵심 내용과 정확성은 대부분 동일하게 유지되었으며, 문장 표현과 설명 방식만 일부 달라졌습니다.

이는 AI Study Assistant가 Retriever를 통해 검색한 PDF 내용을 Context로 사용하기 때문입니다.

실제 프로젝트에서는 Retriever가 검색한 문서를 `format_docs()`를 통해 하나의 Context로 변환한 후 Prompt에 전달하고, GPT-4o-mini가 해당 Context를 기반으로 답변을 생성합니다.

따라서 Temperature보다 **검색된 Context가 답변 품질에 더욱 큰 영향을 미친다**는 것을 확인할 수 있었습니다.

---

## Max Tokens 분석

Max Tokens는 답변 길이에 가장 큰 영향을 주는 Parameter였습니다.

값이 증가할수록 더 많은 설명과 예시를 포함하는 답변을 생성하였으며, 답변의 정확성은 유지하면서 설명의 깊이가 증가하는 모습을 확인할 수 있었습니다.

특히 Max Tokens를 **1000**으로 설정하였을 때 가장 자연스럽고 완성도 높은 답변을 생성하였습니다.

---

## 종합 분석

이번 실험에서는 Temperature와 Max Tokens를 각각 변경하면서 답변의 차이를 비교하였습니다.

Temperature는 답변의 표현 방식에는 영향을 주었지만, RAG 시스템에서는 검색된 Context를 기반으로 답변을 생성하기 때문에 핵심 내용에는 큰 변화가 없었습니다.

반면 Max Tokens는 답변의 길이와 설명의 깊이에 직접적인 영향을 주었으며, 사용자 입장에서 가장 체감하기 쉬운 Parameter임을 확인할 수 있었습니다.

### 종합 비교

| 비교 항목 | Temperature | Max Tokens |
|-----------|-------------|------------|
| 답변 정확성 | 거의 동일 | 거의 동일 |
| 답변 길이 | 큰 변화 없음 | 값이 증가할수록 길어짐 |
| 표현 방식 | 다양성이 조금 증가 | 큰 변화 없음 |
| 설명의 깊이 | 큰 변화 없음 | 값이 증가할수록 증가 |
| 사용자 체감 | 비교적 적음 | 비교적 큼 |

이번 실험을 통해 **RAG 기반 PDF 질의응답 시스템에서는 Temperature보다 검색된 Context와 Max Tokens 설정이 사용자 경험에 더 큰 영향을 준다**는 점을 확인할 수 있었습니다.

---

# 7. 프로젝트 최종 설정

Parameter 실험 결과를 바탕으로 AI Study Assistant 프로젝트에서는 다음과 같은 설정을 최종적으로 적용하였습니다.

| Parameter | 최종 설정 | 선정 이유 |
|-----------|----------:|-----------|
| **Temperature** | **0.3** | 문서 기반 답변의 정확성과 안정성을 유지하면서 자연스러운 문장을 생성하기 위해 적용하였습니다. |
| **Max Tokens** | **1000** | 답변이 중간에 잘리지 않고 충분한 설명과 예시를 제공하기 위해 적용하였습니다. |

## 최종 설정 선정 이유

AI Study Assistant는 사용자가 업로드한 PDF를 기반으로 답변을 제공하는 **RAG(Retrieval-Augmented Generation)** 시스템입니다.

따라서 새로운 내용을 생성하는 것보다 **검색된 문서를 정확하게 전달하는 것**이 가장 중요한 목표입니다.

Temperature 실험 결과에서는 값을 변경하더라도 답변의 핵심 내용은 대부분 동일하게 유지되었으며, 문장 표현과 설명 방식만 일부 달라지는 것을 확인하였습니다.

반면 Max Tokens는 답변의 길이와 설명의 깊이에 직접적인 영향을 주었으며, **1000**으로 설정하였을 때 가장 자연스럽고 완성도 높은 답변을 제공하였습니다.

이러한 실험 결과를 바탕으로 프로젝트에서는 다음과 같은 Parameter를 최종 설정으로 적용하였습니다.

- **Temperature : 0.3**
- **Max Tokens : 1000**

---

# 8. 결론

이번 실험에서는 AI Study Assistant 프로젝트에서 실제 사용하는 **Temperature**와 **Max Tokens**를 변경하면서 답변의 차이를 비교하였습니다.

실험은 동일한 PDF와 동일한 질문을 사용하여 진행하였으며, Parameter 외의 모든 조건을 동일하게 유지하였습니다.

Temperature를 변경한 결과, 문장 표현에는 일부 변화가 있었지만 답변의 핵심 내용과 정확성은 대부분 동일하게 유지되었습니다.

이는 프로젝트가 Retriever를 통해 검색한 문서를 Context로 사용하여 답변을 생성하기 때문입니다.

반면 Max Tokens는 답변의 길이와 설명의 깊이에 직접적인 영향을 주었으며, 값이 증가할수록 더욱 풍부하고 자세한 설명을 제공하는 것을 확인할 수 있었습니다.

이번 실험을 통해 RAG 기반 시스템에서는 LLM Parameter뿐만 아니라 **Retriever가 검색한 Context가 답변 품질에 매우 중요한 역할을 한다는 점**을 확인할 수 있었습니다.

또한 Max Tokens는 사용자에게 제공되는 정보의 양과 설명의 깊이를 결정하는 중요한 Parameter임을 확인하였으며, AI Study Assistant에서는 **Temperature 0.3**, **Max Tokens 1000**이 가장 적합한 설정이라는 결론을 얻을 수 있었습니다.

---

# 9. 개선 사항

이번 실험에서는 실제 프로젝트에서 사용하는 Parameter를 중심으로 비교를 진행하였습니다.

Temperature와 Max Tokens를 변경하면서 답변의 차이를 확인할 수 있었지만, 보다 다양한 환경에서 실험을 수행한다면 프로젝트의 성능을 더욱 객관적으로 분석할 수 있을 것으로 생각합니다.

향후에는 다음과 같은 방향으로 추가 실험을 진행할 계획입니다.

- 다양한 종류의 PDF를 활용한 Parameter 비교
- 문서 길이에 따른 답변 품질 비교
- 요약형, 설명형, 응용형 등 다양한 질문 유형에 대한 성능 비교
- 실제 사용자 질문을 활용한 응답 품질 분석
- 다양한 LLM 모델을 적용하여 성능 비교

이와 같은 추가 실험을 수행한다면 프로젝트 환경에 더욱 적합한 Parameter를 선정할 수 있을 것으로 기대합니다.

---

# 마무리

이번 Parameter 실험을 통해 AI Study Assistant 프로젝트에 적합한 LLM 설정을 선정할 수 있었습니다.

또한 동일한 문서와 동일한 질문을 기반으로 Parameter만 변경하여 비교함으로써, 각 Parameter가 답변 품질에 미치는 영향을 확인할 수 있었습니다.

앞으로도 다양한 실험을 통해 프로젝트를 지속적으로 개선하고, 더욱 정확하고 안정적인 PDF 기반 AI 학습 도우미를 구현해 나갈 예정입니다.