from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


class CreativeAgent:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

    def generate_content(self, strategy: str, count: int = 3) -> str:
        prompt = ChatPromptTemplate.from_template(
            """你是高级文案创意专家。根据以下营销策略，生成{count}条高质量营销内容（标题+正文+CTA）：

            {strategy}
            """
        )
        chain = prompt | self.llm
        return chain.invoke({"strategy": strategy, "count": count}).content