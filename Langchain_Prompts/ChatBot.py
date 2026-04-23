from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage 
#The main use of SystemMessage, HumanMessage, and AIMessage is to represent a conversation in a structured way for chat-based LLMs.We use these message classes to format conversation context by role. SystemMessage sets instructions, HumanMessage captures user queries, and AIMessage stores model replies. This is useful for building chatbots, preserving memory, and sending structured prompts to chat models.

load_dotenv()

model = ChatGoogleGenerativeAI(model="models/gemini-2.5-flash")

chat_history = [
    SystemMessage(content='You are a helpful AI assistant')
]

while True:
    user_input = input('You: ')
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI: ",
    result.content)

print(chat_history)