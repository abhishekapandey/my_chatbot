import uuid

import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
import json

class DisplayResultStreamlit:
    def __init__(self, usecase,graph,user_message):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message


    def display_result_on_ui(self):
        usecase = self.usecase
        graph = self.graph
        user_message = self.user_message
        if "thread_id" not in st.session_state:
            st.session_state.thread_id = str(uuid.uuid4())

        config = {"configurable": {"thread_id": st.session_state.thread_id}}
        print(f"thread_id: {st.session_state.thread_id}")
        if usecase =="Chatbot with Memory":
            response =graph.invoke({"messages": [{"role": "user", "content": user_message}]},config)

            #print(f"Response: {response["messages"]}")   
            for msg in response["messages"]:
                    print(f"Message: {msg}")
                    role = "user" if msg.type =="human" else "assistant"
                    with st.chat_message(role):
                        st.markdown(msg.content)

        elif usecase =="Chatbot with Tools & Memory":
            response =graph.invoke({"messages": [{"role": "user", "content": user_message}]},config)
        
            #print(f"Response: {response["messages"]}")   
            for msg in response["messages"]:
                print(f"Message: {msg}")
                role = "user" if msg.type =="human" else "assistant"
                with st.chat_message(role):
                    if not msg.content=="":
                        st.markdown(msg.content)
                    

    
                    


