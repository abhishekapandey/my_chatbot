from src.state.state import State

class ChatbotWithToolNode:
    """
    Basic Chatbot with Tool Node implementation
    """

    def __init__(self,model):
        self.llm = model

    def create_chatbot_with_tools(self, tools):
        """
        Returns a chatbot node function. 
        """
        print("Entered Chatbot Node")
        llm_with_tools = self.llm.bind_tools(tools)
        print("Bind tool is done")

        def chatbot_node(state:State):
            """
            Chatbot logic for processing the input state and returning a response.
            Use tool if needed otherwise answer with LLM. Keep the answer brief. Not more than 60 words
            Do not use more than 500 token for each task. Tell them "I am not able to answer this question"
            """
            print("LLM wth tools Done")
            response = [llm_with_tools.invoke(state["messages"])]
            #print(f"Response with tool: {response}")
            return {"messages": response}
        
        return chatbot_node

    def summarise_response(self, state: State):
        last_content = state["messages"][-1].content
        summary = self.llm.invoke(
        [
            {"role": "system", "content": "Summarize the following response in less than 100 words."},
            {"role": "user", "content": last_content}
        ],
        tool_choice="none")
        #print(f"Summary:{summary}")
        
        return {"messages": [summary]}


   
    