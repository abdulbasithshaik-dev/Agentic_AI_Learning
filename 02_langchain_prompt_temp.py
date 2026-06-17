from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")

prompt=ChatPromptTemplate(  #use ChatPromptTemplate when you have many pramters to format in the prompt like tuples inside a list but if you have only one parameter use PromptTemplate
    [("system","You are a helpful assistant that writes poems about nature."),
     ("human","{topic}")]

)
    
formatted_prompt=prompt.invoke({"topic":"the beauty of nature in 4 lines."})
response=llm.invoke(formatted_prompt)
content=response.content
print(type(content),content)
