import streamlit as st
import os
from src.ui.uiconfigfile import Config

class LoadStreamLitUI:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_streamlit_ui(self):
        st.set_page_config(page_title= "" + self.config.get_page_title(), layout="wide")
        st.header("" + self.config.get_page_title())

        with st.sidebar:
            # Get options from config
            llm_options = self.config.get_llm_options()
            usecase_options = self.config.get_usecase_options()

            #Model Provider Selection
            self.user_controls["selected_llm"] = st.selectbox("Select Model Provider",llm_options)

            if self.user_controls["selected_llm"]=="Groq":
                #Model Selection
                model_options = self.config.get_groq_model_options()
                self.user_controls["selected_model"] = st.selectbox("Select Model",model_options)
                self.user_controls["GROQ_API_KEY"] = st.session_state["GROQ_API_KEY"] = st.text_input("API Key", type="password")
                # Validate API Key
                if not self.user_controls["GROQ_API_KEY"]:
                    st.warning(" Please enter your GROQ API Key to proceed.")

            # Use Case Selection
            self.user_controls["selected_usecase"] = st.selectbox("Select Usecases", usecase_options)
            if self.user_controls["selected_usecase"]=="Chatbot with Tools & Memory":
                self.user_controls["TAVILY_API_KEY"] = st.session_state["TAVILY_API_KEY"] = st.text_input("Tavily API Key", type="password")



        return self.user_controls




