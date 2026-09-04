from langgraph.graph import StateGraph, START, END
from src.state.state import State
from src.nodes.chatbot_with_memory_node import ChatbotWithMemoryNode
from src.nodes.chatbot_with_tool_node import ChatbotWithToolNode
from langgraph.checkpoint.memory import InMemorySaver
import streamlit as st
from src.tools.search_tools import get_tools,create_tool_node
from langgraph.prebuilt import tools_condition, ToolNode


memory = InMemorySaver()

class GraphBuilder:

    def __init__(self,model):
        self.llm = model
        self.graph_builder = StateGraph(State)

    def mybasicchatbot(self):
        """
        Builds a chatbot with memory graph using LangGraph,
        This method initializes a chatbot node using the "ChatbotWithMemoryNode" class and integrates it into the graph.
        The chatbot node is set as both the entry and exit point of the graph.
        """
        self.basic_chatbot_node = ChatbotWithMemoryNode(self.llm)
        self.graph_builder.add_node("chatbot",self.basic_chatbot_node.basic_chatbot)

        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_edge("chatbot",END)

    def chatbot_with_tools_graph(self):
        """
        Use tools only if question cannot be answered with LLM.
        Builds an advance chatbot graph with tool integrations using LangGraph,
        
        This method initializes a chatbot node with tool capabilities using the "ChatbotWithToolNode" class and integrates it into the graph.
        The chatbot node is set the entry of the graph.
        "When using tavily_search, always call it with a single 'query' string parameter (a search query), never a 'url' parameter."
        Keep the final answer sort & brief. Final response should be of less thn 100 words.
        """
        ## Define the tool and tool node
        tools = get_tools()
        tool_node = create_tool_node(tools)

        ## Define the LLM
        llm = self.llm

        ## Defne the chatbot node
        obj_chatbot_with_tool_node = ChatbotWithToolNode(llm)
        chatbot_node = obj_chatbot_with_tool_node.create_chatbot_with_tools(tools)
        summarise_node = obj_chatbot_with_tool_node.summarise_response
        print("Chatbot node in Graph")

        ## Add nodes
        self.graph_builder.add_node("chatbot",chatbot_node)
        self.graph_builder.add_node("tools",tool_node)
        self.graph_builder.add_node("summarise",summarise_node)
        #print(f"Process: {self.basic_chatbot_node.process}")
        print("START Chatbot")
        self.graph_builder.add_edge(START,"chatbot")
        print("START Chatbot khatam")
        self.graph_builder.add_conditional_edges("chatbot",tools_condition)
        print("Chatbot conditional edge")
        self.graph_builder.add_edge("tools","chatbot")
        print("tool chatbot")
        self.graph_builder.add_edge("chatbot","summarise")
        self.graph_builder.add_edge("summarise",END)
        print(f"Chatbot with Tools Loaded")


    def setup_graph(self,usecase:str):
        """
        Sets up the graph for the selected use case.
        """
        
        if usecase== "Chatbot with Memory":
            self.mybasicchatbot()
            
            compiled_graph = self.graph_builder.compile(checkpointer=memory)

            return compiled_graph
        
        elif usecase== "Chatbot with Tools & Memory":
            self.chatbot_with_tools_graph()
                    
            compiled_graph = self.graph_builder.compile(checkpointer=memory)
        
            return compiled_graph

        elif usecase== "Chatbot with RAG + Tool + Memory":
            self.chatbot_with_tools_graph()
                            
            compiled_graph = self.graph_builder.compile(checkpointer=memory)
                
            return compiled_graph




