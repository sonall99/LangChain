from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.runnables import RunnableParallel
load_dotenv()

model1=ChatGroq(model="llama-3.3-70b-versatile")
model2=ChatGoogleGenerativeAI(model="models/gemini-2.5-flash")

#tempalte 1
template1 = PromptTemplate(
    template="WRITE A summary on this REPORT {text}",
    input_variables= ['text']
)
#tempalte 2
template2 = PromptTemplate(
    template="WRITE A 5 quiz based on this summary {text}",
    input_variables= ['text']
)
#tempalte 3
template3 = PromptTemplate(
    template="Merge both summary and quiz into single document \n notes {notes} and quiz {quiz}." ,
    input_variables= ['notes','quiz']
)
parser=StrOutputParser()

parallel_chain=RunnableParallel({
    'notes':template1|model1|parser,
    'quiz':template2|model2|parser
})
merge_chain= template3|model1|parser

chain=parallel_chain|merge_chain

text='Linear Regression is a simple machine learning algorithm used to model the relationship between variables by fitting a straight line to data, it predicts outputs using an equation like y=mx+by = mx + by=mx+b, minimizes error using techniques like Mean Squared Error, is easy to understand and fast to train, but struggles with non-linear data and is sensitive to outliers.'

result= chain.invoke({'text':text})

print(result)
chain.get_graph().print_ascii()