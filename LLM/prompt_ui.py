from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = ChatOpenAI(model="gpt-5-nano")

st.header("LLM Research Tool")

user_input = st.text_input("Enter your prompt here")

if st.button("Submit"):
    result = model.invoke(user_input)
    st.write(result.content)
