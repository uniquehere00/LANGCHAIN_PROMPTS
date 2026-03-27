### system message , human message and ai message.
# system message is always on top, human message is in the middle and ai message is at the bottom.

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()   

model = ChatGroq(model = "llama-3.1-8b-instant", temperature = 0.3, max_completion_tokens = 70)

messages = [
    SystemMessage(content="You are a helpful assistant"),
    HumanMessage(content="Tell me about langchain")
    ]

result = model.invoke(messages)

messages.append(AIMessage(content=result.content))

print(messages)