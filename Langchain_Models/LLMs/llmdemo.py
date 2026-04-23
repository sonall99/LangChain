from langchain_openai import OpenAI
from dotenv import load_dotenv  # env file se secret key ko load krta h in current file

load_dotenv()

llm=OpenAI(model="gpt-3.5")
result = llm.invoke("What is capital of india")

print(result)
