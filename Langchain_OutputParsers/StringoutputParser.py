# alternate of string output parser
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

model=ChatGoogleGenerativeAI(model="models/gemini-2.5-flash")

#tempalte 1
template1 = PromptTemplate(
    template="WRITE A DETAILED REPORT ON {topic}",
    input_variables= ['topic']
)

prompt=template1.invoke({'topic':'black hole'})

result=model.invoke(prompt)
print(result.content)

