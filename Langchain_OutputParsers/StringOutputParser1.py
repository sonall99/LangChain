#with the help of string output parser
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model=ChatGoogleGenerativeAI(model="models/gemini-2.5-flash")

#tempalte 1
template1 = PromptTemplate(
    template="WRITE A DETAILED REPORT ON {topic}",
    input_variables= ['topic']
)
parser=StrOutputParser()

chain=template1 | model | parser 
result=chain.invoke({'topic':"blcak hole"})
print(result)