from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from a .env file
chat_model = ChatOpenAI(model_name="gpt-4", temperature=1.5, max_completion_tokens=20)

result = chat_model.invoke("What is the capital of France?")

print(result.content)