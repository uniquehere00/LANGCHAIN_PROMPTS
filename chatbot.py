from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

model = ChatGroq(model = "llama-3.1-8b-instant", temperature = 0.3, max_completion_tokens = 70)

chat_history = [
    SystemMessage(content="You are a helpful ai assistant")
]

while True:
    user_input = input('You: ')
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI: ", result.content) 
print("Chat History: ", chat_history)
