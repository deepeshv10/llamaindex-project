from dotenv import load_dotenv
from llama_index.llms.google_genai import GoogleGenAI

load_dotenv()

llm = GoogleGenAI(model="gemini-2.5-flash-lite")
resp = llm.complete("Write a very short poem about a dog")
print(resp)