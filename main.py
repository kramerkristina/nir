import os
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

prompt = ChatPromptTemplate.from_messages([
    ("system", "Ты - технический ассистент. Отвечай кратко и структурированно."),
    ("user", "Назови 3 главных преимущества использования {tech} в разработке."),
])

llm = ChatOpenAI(
    model="qwen3.8-flash-next",
    api_key=os.getenv("AXFORGE_API_KEY"),
    base_url="https://api.axforge.ai/v1",
    temperature=0.3,
)

chain = (prompt | llm | StrOutputParser()).with_retry(
    stop_after_attempt=3,
    wait_exponential_jitter=True,
)

print("Отправляю запрос в AxForge...")
response = chain.invoke({"tech": "LLM"})
print("\nОтвет модели:\n", response)