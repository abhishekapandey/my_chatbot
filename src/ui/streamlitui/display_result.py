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
            
            #print(f"Response: {response}")
            human = response["messages"][0]
            assistant = response["messages"][-1]
            #tokens_used = response.response_metadata['token_usage']['total_tokens']
            total_tokens = sum(
                m.usage_metadata['total_tokens']
                for m in response['messages']
                if hasattr(m, 'usage_metadata') and m.usage_metadata
                )

            result = [response["messages"][0]]
            for i in range(1, len(response["messages"])):
                if response["messages"][i].type=="human":
                    print("yes")
                    answer = response["messages"][i-1]
                    print(answer)
                    result.append(answer)
                    question = response["messages"][i]
                    print(question)
                    result.append(question)
            result.append(response["messages"][-1])
            msg = response["messages"]

            #result = [msg[0],msg[i-1] for i in range(1,len(msg)) if msg[i]=="human",msg[-1]]


            print(f"Result: 100{result}")
            #print(f"Result: 100{result}")
            
            for msg in result:
                #print(f"Message: {msg}")
                messages2show = []
                role = "user" if msg.type =="human" else "assistant"
                with st.chat_message(role):
                    st.markdown(f"{msg.content}, Tokens used: {total_tokens}")

        elif usecase =="Chatbot with RAG + Tool + Memory":
                    response =graph.invoke({"messages": [{"role": "user", "content": user_message}]},config)
                    
                    #print(f"Response: {response}")
                    human = response["messages"][0]
                    assistant = response["messages"][-1]
                    #tokens_used = response.response_metadata['token_usage']['total_tokens']
                    total_tokens = sum(
                        m.usage_metadata['total_tokens']
                        for m in response['messages']
                        if hasattr(m, 'usage_metadata') and m.usage_metadata
                        )
        
                    result = [response["messages"][0]]
                    for i in range(1, len(response["messages"])):
                        if response["messages"][i].type=="human":
                            print("yes")
                            answer = response["messages"][i-1]
                            print(answer)
                            result.append(answer)
                            question = response["messages"][i]
                            print(question)
                            result.append(question)
                    result.append(response["messages"][-1])
                    msg = response["messages"]
        
                    #result = [msg[0],msg[i-1] for i in range(1,len(msg)) if msg[i]=="human",msg[-1]]
        
        
                    print(f"Result: 100{result}")
                    #print(f"Result: 100{result}")
                    
                    for msg in result:
                        #print(f"Message: {msg}")
                        messages2show = []
                        role = "user" if msg.type =="human" else "assistant"
                        with st.chat_message(role):
                            st.markdown(f"{msg.content}, Tokens used: {total_tokens}")

    


                
                    

    
                    


