# 목차

1. Parameter란 무엇인가
2. 프로젝트에서 사용한 Parameter
3. Parameter 실험 목적
4. 실험 환경
5. 실험 결과
6. 결과 분석
7. 프로젝트 최종 설정
8. 결론
9. 개선 사항

# 05_ParameterTest

## 1. Parameter란 무엇인가

Parameter는 LLM(Large Language Model)의 답변 생성 방식을 제어하는 설정값이다.

같은 질문을 입력하더라도 Parameter 값에 따라 답변의 길이, 표현 방식, 창의성, 안정성 등이 달라질 수 있다.

이번 프로젝트에서는 OpenAI의 GPT-4o-mini 모델을 사용하였으며, 실제 프로젝트에서 사용한 **temperature**와 **max_tokens** Parameter를 변경하여 답변의 차이를 비교하였다.

---

# 2. 프로젝트에서 사용한 Parameter

본 프로젝트에서는 다음 두 가지 Parameter를 사용하였다.

| Parameter | 설명 | 프로젝트 설정 |
|-----------|------|--------------|
| **temperature** | 답변의 창의성과 다양성을 조절하는 값 | **0.3** |
| **max_tokens** | 생성 가능한 최대 토큰 수를 제한하여 답변 길이를 조절하는 값 | **1000** |

---

# 3. Parameter 실험 목적

LLM Parameter 값에 따라 답변 품질이 어떻게 달라지는지 확인하기 위해 실험을 진행하였다.

AI Study Assistant는 LangChain 기반의 **RAG(Retrieval-Augmented Generation)** 시스템으로, 업로드한 PDF의 내용을 검색(Retrieval)한 후 LLM이 해당 내용을 바탕으로 답변을 생성한다.

따라서 Parameter를 변경했을 때 다음과 같은 항목이 실제 답변에 어떤 영향을 주는지 확인하고자 하였다.

- Temperature 변경에 따른 답변의 표현 방식 변화
- Max Tokens 변경에 따른 답변 길이 변화
- 답변의 정확성과 안정성 비교
- 프로젝트에 적합한 Parameter 선정

---

# 4. 실험 환경

| 항목 | 내용 |
|------|------|
| 프로젝트 | AI Study Assistant |
| LLM | GPT-4o-mini |
| Embedding Model | text-embedding-3-small |
| Framework | LangChain |
| Vector DB | Chroma |
| 동일 PDF | 웹 데이터.pdf |
| 비교 방법 | 동일한 PDF와 동일한 질문을 사용하고 Parameter만 변경하여 비교 |
| 실험 대상 | Temperature, Max Tokens |

실험은 동일한 PDF를 업로드한 후 동일한 질문을 사용하여 Parameter만 변경하는 방식으로 진행하였다.

## 질문 유형

### ① 요약형 질문

> 업로드한 PDF 내용을 요약해주세요.

### ② 응용형 질문

> 업로드한 PDF 내용을 바탕으로 웹 스크래핑을 진행하기 전에 반드시 확인해야 하는 사항을 단계별로 설명해주세요.

---

# 5. 실험 결과

## 5.1 Temperature 실험

Temperature는 답변의 창의성과 다양성을 조절하는 Parameter이다.

본 실험에서는 동일한 PDF와 동일한 질문을 사용한 상태에서 Temperature 값만 변경하여 답변의 차이를 비교하였다.

### Temperature 실험 결과

| Temperature | 결과 |
|-------------|------|
| **0.0** | 핵심 내용 중심의 안정적인 답변을 생성하였다. |
| **0.3** | 핵심 내용을 유지하면서 자연스럽게 설명하였다. |
| **0.7** | 문장 표현이 조금 다양해졌지만 핵심 내용은 동일하였다. |
| **1.0** | 문장 구성과 예시 표현이 조금 다양해졌으나 답변 내용은 크게 달라지지 않았다. |

---

## 요약형 질문 실험

### Temperature = 0.0

<p align="center">
    <img src="../images/parameter/요약형질문 temperature 0.0.png" width="80%">
</p>

<p align="center">
<b>Temperature = 0.0</b>
</p>

<br>

### Temperature = 1.0

<p align="center">
    <img src="../images/parameter/요약형질문 temperature 1.0.png" width="80%">
</p>

<p align="center">
<b>Temperature = 1.0</b>
</p>

---

## 응용형 질문 실험

### Temperature = 0.0

<p align="center">
    <img src="../images/parameter/응용형질문 temperature 0.0.png" width="80%">
</p>

<p align="center">
<b>Temperature = 0.0</b>
</p>

<br>

### Temperature = 1.0

<p align="center">
    <img src="../images/parameter/응용형질문 temperature 1.0.png" width="80%">
</p>

<p align="center">
<b>Temperature = 1.0</b>
</p>

---

### Temperature 실험 결과 분석

요약형 질문과 응용형 질문 모두에서 Temperature를 변경하며 비교한 결과, 핵심 내용은 대부분 동일하게 유지되었다.

Temperature 값이 높아질수록 문장 표현과 설명 방식은 조금 더 다양해졌지만, RAG 시스템은 Retriever가 검색한 PDF 내용을 기반으로 답변을 생성하기 때문에 답변의 정확성과 핵심 정보에는 큰 차이가 나타나지 않았다.

또한 Temperature를 1.0으로 설정하더라도 문장 구성이나 예시 표현만 일부 달라졌을 뿐, PDF의 핵심 내용을 벗어나는 답변은 생성되지 않았다.

이를 통해 RAG 시스템에서는 Temperature보다 Retriever가 검색한 문서(Context)가 답변 품질에 더 큰 영향을 미친다는 것을 확인할 수 있었다.

---

## 5.2 Max Tokens 실험

Max Tokens는 LLM이 생성할 수 있는 최대 토큰 수를 제한하는 Parameter이다.

본 실험에서는 Temperature를 **0.3**으로 고정한 상태에서 Max Tokens만 변경하여 답변 길이와 설명의 차이를 비교하였다.

### Max Tokens 실험 결과

| Max Tokens | 결과 |
|------------|------|
| **300** | 핵심 내용 위주로 간결하게 답변하였다. |
| **500** | 필요한 내용을 대부분 포함하며 적절한 길이로 설명하였다. |
| **1000** | 충분한 설명과 예시를 포함하여 가장 완전한 답변을 생성하였다. |

---

## Max Tokens 실험 화면

### Max Tokens = 300

<p align="center">
    <img src="../images/parameter/tokens 300.png" width="80%">
</p>

<p align="center">
<b>Max Tokens = 300</b>
</p>

<br>

### Max Tokens = 500

<p align="center">
    <img src="../images/parameter/tokens 500.png" width="80%">
</p>

<p align="center">
<b>Max Tokens = 500</b>
</p>

<br>

### Max Tokens = 1000

<p align="center">
    <img src="../images/parameter/tokens 1000.png" width="80%">
</p>

<p align="center">
<b>Max Tokens = 1000</b>
</p>

---

### Max Tokens 실험 결과 분석

Max Tokens를 변경한 결과, 답변의 핵심 내용은 대부분 동일하였지만 답변 길이에는 차이가 나타났다.

Max Tokens를 **300**으로 설정했을 때는 핵심 내용 위주의 간결한 답변을 생성하였으며, 일부 설명과 예시가 생략되었다.

**500**에서는 필요한 내용을 대부분 포함하면서도 적절한 길이의 답변을 제공하였다.

**1000**에서는 상세한 설명과 예시까지 포함하여 가장 완전한 답변을 생성하였으며, 답변이 중간에 잘리는 현상도 발생하지 않았다.

이를 통해 Max Tokens는 답변의 **정확성보다는 설명의 깊이와 길이에 직접적인 영향을 주는 Parameter**임을 확인할 수 있었다.

---

# 6. 결과 분석

## Temperature 분석

Temperature를 변경하여 실험한 결과, 답변의 핵심 내용은 거의 동일하였다.

이는 RAG 시스템이 Retriever를 통해 PDF 내용을 Context로 제공하기 때문에 LLM이 문서 내용을 기반으로 답변을 생성하기 때문이다.

Temperature 값이 증가할수록 문장 표현과 설명 방식은 조금 다양해졌지만, 답변의 정확성과 핵심 내용은 유지되었다.

즉, Temperature는 **답변의 표현 방식에는 영향을 주었지만, 문서 기반 답변의 정확성에는 큰 영향을 주지 않았다.**

---

## Max Tokens 분석

Max Tokens는 답변 길이에 가장 큰 영향을 주었다.

300에서는 핵심 내용 위주의 간결한 답변을 생성하였으며, 500에서는 필요한 내용을 충분히 포함한 적절한 길이의 답변을 제공하였다.

1000에서는 예시와 상세 설명까지 포함되어 가장 완전한 답변을 생성하였다.

즉, Max Tokens는 **답변의 품질보다 설명의 깊이와 길이에 영향을 주는 Parameter**임을 확인하였다.

---

## 종합 분석

| 비교 항목 | Temperature | Max Tokens |
|-----------|-------------|------------|
| 답변 품질 | 핵심 내용은 거의 동일 | 핵심 내용은 동일 |
| 응답 길이 | 큰 변화 없음 | 값이 증가할수록 길어짐 |
| 표현 방식 | 다양성이 조금 증가 | 큰 변화 없음 |
| 안정성 | 모든 설정에서 안정적 | 모든 설정에서 안정적 |
| 정확성 | 대부분 동일 | 대부분 동일 |

### 종합 결과

이번 실험에서는 Temperature보다 **Max Tokens가 사용자에게 체감되는 변화가 더 크게 나타났다.**

Temperature는 문장의 표현 방식과 설명 스타일에만 일부 영향을 주었으며, RAG 시스템에서는 Retriever가 검색한 PDF 내용을 기반으로 답변을 생성하기 때문에 핵심 내용은 대부분 동일하게 유지되었다.

반면 Max Tokens는 답변 길이와 설명의 깊이에 직접적인 영향을 주었으며, 값이 증가할수록 더욱 자세한 설명과 예시를 포함하는 답변을 생성하였다.

이를 통해 AI Study Assistant와 같은 **RAG 기반 PDF 질의응답 시스템에서는 Temperature보다 Max Tokens 설정이 사용자 경험에 더 큰 영향을 줄 수 있음을 확인하였다.**

---

# 7. 프로젝트 최종 설정

실험 결과를 바탕으로 AI Study Assistant 프로젝트에서는 다음과 같은 Parameter를 최종 설정으로 사용하였다.

| Parameter | 최종 설정 | 선택 이유 |
|-----------|----------|-----------|
| **temperature** | **0.3** | 문서 기반 답변의 정확성을 유지하면서 자연스러운 문장을 생성하기 위해 선택하였다. |
| **max_tokens** | **1000** | 답변이 잘리지 않고 충분한 설명과 예시를 제공하기 위해 선택하였다. |

## 최종 설정 선정 이유

AI Study Assistant는 **RAG 기반 PDF 질의응답 시스템**으로, 사용자가 업로드한 PDF의 내용을 정확하게 전달하는 것이 가장 중요한 목표이다.

Temperature 실험 결과, 값을 변경하여도 핵심 내용은 대부분 동일하였으며 문장 표현과 설명 방식만 일부 달라지는 것을 확인하였다.

반면 Max Tokens는 답변의 길이와 설명의 깊이에 직접적인 영향을 주었으며, 1000으로 설정했을 때 가장 충분한 정보를 제공하였다.

따라서 본 프로젝트에서는 정확성과 안정성을 유지하면서도 충분한 설명을 제공하기 위해 다음과 같이 설정하였다.

- **Temperature : 0.3**
- **Max Tokens : 1000**

---

# 8. 결론

이번 실험에서는 LLM의 대표적인 Parameter인 **Temperature**와 **Max Tokens**를 변경하면서 답변의 차이를 비교하였다.

Temperature는 문장 표현과 설명 방식에는 일부 영향을 주었지만, RAG 시스템에서는 Retriever가 제공한 PDF 내용을 기반으로 답변을 생성하기 때문에 핵심 내용과 정확성은 대부분 동일하게 유지되었다.

반면 Max Tokens는 답변 길이에 직접적인 영향을 주었으며, 값이 증가할수록 더욱 자세한 설명과 예시를 포함한 답변을 생성하였다.

이번 실험을 통해 AI Study Assistant와 같은 **RAG 기반 PDF 질의응답 시스템에서는 Temperature보다 Retriever가 제공하는 Context의 영향이 더욱 크며, Max Tokens는 답변의 완성도와 사용자 경험에 직접적인 영향을 준다는 것을 확인하였다.**

최종적으로 **Temperature는 0.3**, **Max Tokens는 1000**을 선택하여 정확성과 안정성을 유지하면서도 충분한 설명을 제공할 수 있도록 프로젝트를 구성하였다.

---

# 개선 사항

이번 실험은 실제 프로젝트에서 사용한 **Temperature**와 **Max Tokens**를 중심으로 진행하였다.

향후에는 다양한 환경에서 Parameter를 추가로 비교한다면 더욱 신뢰성 있는 결과를 얻을 수 있을 것으로 생각한다.

향후 개선 방향은 다음과 같다.

- 다양한 종류의 PDF를 이용한 Parameter 비교
- 문서 길이에 따른 답변 품질 비교
- 요약형, 설명형, 응용형 등 다양한 질문 유형에 대한 성능 비교
- 실제 사용자 질의를 활용한 응답 품질 비교

이와 같은 추가 실험을 수행한다면 프로젝트의 최적 Parameter를 더욱 객관적으로 선정할 수 있을 것으로 기대된다.