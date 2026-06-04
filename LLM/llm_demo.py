from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-5-nano", temperature=1.5)

result = llm.invoke("What is the capital of India, explain in 5 lines?")

print(result.content)
