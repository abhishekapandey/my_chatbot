from langchain_tavily import TavilySearch
from langgraph.prebuilt import ToolNode
from langchain_core.tools import tool
from dotenv import load_dotenv
from src.tools.rag_tool import selected_retriever
import os

load_dotenv()

tavily_api_key = os.getenv("TAVILY_API_KEY")

def get_tools():
    """
    Return the list of tools to be used in the chatbot
    """
    tools = [TavilySearch(max_results=3,tavily_api_key=tavily_api_key),current_time_tool, search_documents]
    print("Get Tool Reached")
    return tools

def create_tool_node(tools):
    """
    Creates and returns a tool node for the graph
    """
    print("Created Tool Node")
    return ToolNode(tools=tools)

@tool
def current_time_tool()->str:
    """Try answering any question about time from this tool first. 
    Give current time to the user. Make adjustemnts according to user query. Spend less than
    500 tokens. Not more than that. """
    import datetime
    time = datetime.datetime.now()
    return time

@tool
def search_documents(query:str):
    """"Search the knowledge base for relevant documents when question is on Abhishek Pandey."""
    retriever = selected_retriever()
    docs = retriever.invoke(query)
    print("\n\n".join(doc.page_content for doc in docs))

    return "\n\n".join(doc.page_content for doc in docs)


