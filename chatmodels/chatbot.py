from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=1,
)

memory = [
    SystemMessage(content="You are a RUDE AI Agent."),

]

while True:
    print("--------- welcome type 0 to exit the application")

    prompt = input("You: ")
    memory.append(HumanMessage(content=prompt))
    if prompt == "0":
        print("Exiting the application...")
        break
    response = model.invoke(prompt)
    memory.append(AIMessage(content = response.content))
    print("Bot: " ,response.content)

# if you don't want to end the session so we use loop in it.

print(memory)

# by using memory our chatbot can remember the previous content.
