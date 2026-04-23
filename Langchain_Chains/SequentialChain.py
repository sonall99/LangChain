from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

model=ChatGroq(model="llama-3.3-70b-versatile")

parser=StrOutputParser()
#tempalte 1
template1 = PromptTemplate(
    template="WRITE A DETAILED REPORT ON {topic}",
    input_variables=['topic']
)
#template 2
template2= PromptTemplate(
    template="give 5 line summary on this detailed report {report} ",
    input_variables=['report']
)
chain=template1|model|parser|template2|model|parser

result=chain.invoke({'topic':'black hole'})
print(result)
chain.get_graph().print_ascii()