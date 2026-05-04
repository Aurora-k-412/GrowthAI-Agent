from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


class DataInsightAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0.3)

    def analyze(self, user_data: str, market_trends: str = "") -> str:
        prompt = ChatPromptTemplate.from_template(
            """你是一位资深数据洞察专家。
            根据以下用户行为数据和市场趋势，输出3-5个关键增长机会和洞察：

            用户数据：
            {user_data}

            市场趋势：
            {market_trends}

            请用JSON格式返回：{{"insights": [...], "opportunities": [...]}}
            """
        )
        chain = prompt | self.llm
        result = chain.invoke({"user_data": user_data, "market_trends": market_trends})
        return result.content