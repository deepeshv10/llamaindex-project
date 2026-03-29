from dotenv import load_dotenv
from llama_index.llms.google_genai import GoogleGenAI

load_dotenv()

from llama_index.core.llms import ChatMessage
from llama_index.llms.google_genai import GoogleGenAI

messages = [
    ChatMessage(role="user", content="Hello friend!"),
    ChatMessage(
        role="user", content="Help me decide what to have for dinner."
    ),
]

llm = GoogleGenAI(model="gemini-2.5-flash-lite")
resp = llm.chat(messages)
print(resp)