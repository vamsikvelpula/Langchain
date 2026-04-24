from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4")

result = llm.invoke("What was the capital of India?")

print(result.content)
