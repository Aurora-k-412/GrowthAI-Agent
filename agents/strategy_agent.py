from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


class StrategyAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0.4)

    def create_strategy(self, insights: str) -> str:
        prompt = ChatPromptTemplate.from_template(
            """你是营销策略专家。根据以下洞察，制定多渠道增长策略（微信、抖音、小红书、邮件等）：

            {insights}

            输出应包含：目标、渠道策略、预算分配建议、预期效果。
            """
        )
        chain = prompt | self.llm
        return chain.invoke({"insights": insights}).content