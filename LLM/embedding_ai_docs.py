from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model="text-embedding-3-small")

documents = [
    "The capital of India is New Delhi.",
    "It serves as the seat of the central government, housing the Parliament, the President’s residence, and the Prime Minister’s Office, among others.",
    "New Delhi is located within the National Capital Territory of Delhi in northern India.",
    "It was designed by British architects Edwin Lutyens and Herbert Baker and was officially designated as the capital in 1931, moving from Calcutta.",
    "Today it is a major political, administrative, and cultural hub that hosts national institutions and international diplomacy."
]

result = embedding.embed_documents(documents)

print(str(result))