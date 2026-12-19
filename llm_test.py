from langchain_groq import ChatGroq

from dotenv import load_dotenv
import os
load_dotenv()

os.environ['GROQ_API_KEY'] = os.getenv("groq_api_key")

llm = ChatGroq(model="openai/gpt-oss-20b")
response = llm.invoke("Hello, How are you?")

print(response.content)