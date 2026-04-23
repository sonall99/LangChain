from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenAI(model='gpt-4',temperature=1.5,max_completion_tokens=10) # if temperature's value is around 0 then har same input ke liye same output generate hoga but agr wo 1.5 ke pass h then for every same input it will give different output

result=model.invoke("what is capital of india")

print("result.content")

