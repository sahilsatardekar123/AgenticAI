"""
Simple Langchain Streamlit App with Groq
A beginner-friendly version focusing on core concepts.
"""

import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage,AIMessage
from langchain_core.prompts import ChatPromptTemplate
import os

## Page config
st.set_page_config(page_title="Simple Langchain Chatbot with Groq", page_icon="🤖")

## Title
st.title("🤖 Ultra-Fast AI Chatbot with Groq & LangChain")
st.markdown("Learn Langchain basics with Groq's ultra-fast inferences!")

with st.sidebar:
    st.header("settings")

    ## Api key
    api_key=st.text_input("GROQ API Key", type="password", help="GET free API Key at console.groq.com")

    ## Model Selection
    model_name=st.selectbox(
        "Model",
        ["llama-3.1-8b-instant", "openai/gpt-oss-120b"],
        index=0
    )

    ## clear button
    if st.button("Clear Chat"):
        st.session_state.messages=[]
        st.rerun()

# Intialize chat history
if "messages" not in st.session_state:
    st.session_state.messages=[]

## Initialize LLM
@st.cache_resource
def get_chain(api_key, model_name):
    if not api_key:
        return None
    
    ## Initialize the GROQ Model
    llm=ChatGroq(
        groq_api_key=api_key,
        model_name=model_name,
        temperature=0.7,
        streaming=True)
    
    ## Create prompt templates
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant powered by Groq. Answer questions clearly and concisely."),
        ("user", "{question}")
    ])

    ## create chain
    chain = prompt | llm | StrOutputParser()
    return chain

## get chain
chain=get_chain(api_key,model_name)


if not chain:
    st.warning("Please enter your GROQ API Key in the sidebar to start chatting!.")
    st.markdown("[GET free API Key here](https://console.groq.com)")

else:
    ## Display The chat messages
    for messsage in st.session_state.messages:
        with st.chat_message(messsage["role"]):
            st.write(messsage["content"])

## chat input 
if question:=st.chat_input("Ask me anything"):
    # Add user message to seccion state
    st.session_state.messages.append({"role":"user","content":question})
    with st.chat_message("user"):
        st.write(question)
   
   # generate response
    with st.chat_message("assistant"):
        message_placeholder=st.empty()
        full_response=""

        try:
            # stream response from chain
            for chunk in chain.stream({"question":question}):
                full_response+=chunk
                message_placeholder.markdown(full_response+"▌")

            message_placeholder.markdown(full_response)

            # Add to history
            st.session_state.messages.append({"role":"assistant","content":full_response})

        except Exception as e:
            st.error(f"Error: {e}")
            
## Examples

st.markdown("---")
st.markdown("### 💡 Try these examples:")
col1, col2 = st.columns(2)
with col1:
    st.markdown("- What is LangChain?")
    st.markdown("- Explain Groq's LPU technology")
with col2:
    st.markdown("- How do I learn programming?")
    st.markdown("- Write a haiku about AI")

# Footer
st.markdown("---")
st.markdown("Built with LangChain & Groq | Experience the speed! ⚡")

        
         