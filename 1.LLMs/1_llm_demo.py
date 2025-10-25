from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file   

llm = OpenAI(model="gpt-3.5-turbo-instruct", temperature=0.7)

result = llm.predict("Tell me a joke about programming.")
print(result)