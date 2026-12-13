class AIAgent:

    def __init__(self):
        self.name = "My First AI Agent"

    def respond(self, query):

        if "hello" in query.lower():
            return "Hello! How can I help you?"

        elif "name" in query.lower():
            return f"My name is {self.name}"

        else:
            return "I am your ai assistant."

def get_agent_info():

    return {
        "name": "My First AI Agent",
        "version": "1.0",
        "developer": "Saylani Student"
    }