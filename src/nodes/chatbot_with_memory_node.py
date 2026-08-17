from src.state.state import State

class ChatbotWithMemoryNode:
    """ Chatbot with Memory Implementation"""
    def __init__(self,model):
        self.llm = model

    def basic_chatbot(self,state:State)->dict:
        """ Processes the input state and generates a chatbot response. """
        response = [self.llm.invoke(state['messages'])]
        #print(f"Response:{response}")
        return {"messages":response}
