from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

template = PromptTemplate(
    input_variables=["question"],
    template="Answer the following question in 5 lines: {question}"
)

prompt = template.invoke({"question": "What is the capital of India?"})

result = model.invoke(prompt)

print(result.content)