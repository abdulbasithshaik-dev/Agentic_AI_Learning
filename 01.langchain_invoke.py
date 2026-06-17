from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")

response=llm.invoke("Write a poem about the beauty of nature in 4 lines.")

content=response.content
print(type(content))
print(response.__dict__)