from config import MODEL_NAME, get_openai_client

WEB_SEARCH_TOOL = {
    "type": "web_search_preview"
}

TOOLS = [
    WEB_SEARCH_TOOL,
]

client = get_openai_client()

def web_search(query: str) -> str:
    """
    사용자의 질문을 OpenAI Web Search Tool로 검색하여
    최신 정보를 반환한다.

    Args:
        query (str): 사용자 질문

    Returns:
        str: 검색 결과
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
        raise RuntimeError(f"Web Search 실행 중 오류가 발생했습니다.\n{e}")