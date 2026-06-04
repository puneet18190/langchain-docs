from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = OpenAIEmbeddings(model="text-embedding-3-small")

documents = [
    "The capital of India is New Delhi.",
    "It serves as the seat of the central government, housing the Parliament, the President’s residence, and the Prime Minister’s Office, among others.",
    "New Delhi is located within the National Capital Territory of Delhi in northern India.",
    "It was designed by British architects Edwin Lutyens and Herbert Baker and was officially designated as the capital in 1931, moving from Calcutta.",
    "Today it is a major political, administrative, and cultural hub that hosts national institutions and international diplomacy."
]

query = "Where is new delhi located?"

docs_embedding = embedding.embed_documents(documents)
query_embedding = embedding.embed_query(query)

scores = cosine_similarity([query_embedding], docs_embedding)[0]

index, score = sorted(list(enumerate(scores)), key=lambda x: x[1])[-1]

print("query", query)
print("most similar document", documents[index])
print("similarity score", score)