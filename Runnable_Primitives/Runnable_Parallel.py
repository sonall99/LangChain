from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel

load_dotenv()

prompt1=PromptTemplate(
    template=" Write A joke on {topic}",
    input_variables=['topic']
)
prompt2= PromptTemplate(
    template=" Write a note on {topic} for linkedin "
)
model=ChatGroq(model="llama-3.3-70b-versatile")
parser=StrOutputParser()
chain= RunnableSequence(prompt1,model,parser)
parallelchain=RunnableParallel({
    'joke':chain, 'linkedin':'RunnableSequence(prompt2,model,parser)'}
)
result=parallelchain.invoke({'topic':'AI'})
print(result)



