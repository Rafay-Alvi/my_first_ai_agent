from agent import AIAgent

# Create agent object
agent = AIAgent()

# Take user input
query = input("Ask your AI Agent: ")

# Get agent response
response = agent.respond(query)

# Display response
print(response)