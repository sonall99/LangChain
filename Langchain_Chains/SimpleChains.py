from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
load_dotenv()

model=ChatGroq(model="llama-3.3-70b-versatile")

parser=JsonOutputParser()
#tempalte 1
template1 = PromptTemplate(
    template="WRITE A DETAILED REPORT ON {topic}\n{format_instructions}",
    input_variables=['topic'],
    partial_variables={'format_instructions': parser.get_format_instructions()}
)

chain=template1|model|parser

result=chain.invoke({'topic':'computer'})
print(result)
chain.get_graph().print_ascii()