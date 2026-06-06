import streamlit as st
import openai
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

import os
from dotenv import load_dotenv
load_dotenv()

#
os.environ['LANGCHAIN_API_KEY'] = os.getenv("LANGCHAIN_API_KEY")
os.environ['LANGVCHAIN_TRACING_V2']="true"
os.environ['LANGCHAIN_PROJECT'] = "QA CHatBot"

prompt = ChatPromptTemplate.from_messages([
    ("system","You are a helpassistant. please respond to the user queries"),
    ("user","Question:{question}")
])

def generate_response(question,api_key,llm,temp,max_tokens):
    openai.api_key = api_key
    llm = ChatOpenAI(model=llm)
    output_parser = StrOutputParser()
    chain = prompt | llm | output_parser
    answer = chain.invoke({"question":question})
    return answer

st.title("Enhanced QA Chat Bot OpenAI")
api_key = st.sidebar.text_input("Enter  your openAi api key:",type="password")

llm=st.sidebar.selectbox("Select an Open AI Model",["gpt-4o","gpt-4-turbo","gpt-4"])

temperature=st.sidebar.slider("Temperature",min_value=0.0,max_value=1.0,value=0.7)
max_tokens = st.sidebar.slider("Max Tokens", min_value=50, max_value=300, value=150)

## Main interface for user input
st.write("Go ahead and ask any question")
user_input=st.text_input("You:")

if user_input:
    response=generate_response(user_input, api_key, llm, temperature,max_tokens)
    st.write(response)
else:
    st.write("Please provide query")