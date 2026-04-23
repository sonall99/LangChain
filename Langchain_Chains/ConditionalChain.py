from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser,PydanticOutputParser
from langchain_core.runnables import RunnableBranch,RunnableLambda,RunnableParallel,RunnablePassthrough
from pydantic import BaseModel
from typing import Literal
load_dotenv()

model=ChatGroq(model="llama-3.3-70b-versatile")
parser1= StrOutputParser()

class Feedback(BaseModel):
    sentiment:Literal['positive','negative']

parser2= PydanticOutputParser(pydantic_object=Feedback)


template1 = PromptTemplate(
    template="Classify the sentiment of the following feedback text: {text}\n{format_instructions}",
    input_variables=['text'],
    partial_variables={'format_instructions': parser2.get_format_instructions()}
)

classifier_chain = template1 | model | parser2

prompt2 = PromptTemplate(
    template='Write an appropriate response to this positive feedback:\n{text}',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template='Write an appropriate response to this negative feedback:\n{text}',
    input_variables=['text']
)


branch_chain = RunnableBranch(
    (lambda x: x['sentiment'] == 'positive', prompt2 | model | parser1),
    (lambda x: x['sentiment'] == 'negative', prompt3 | model | parser1),
    RunnableLambda(lambda x: "Could not determine sentiment")
)


chain = (RunnableParallel({
    'sentiment':classifier_chain,
    'text':RunnablePassthrough()} )| 
RunnableLambda(lambda x: {
        "sentiment": x["sentiment"].sentiment,
        "text": x["text"]
    }) | branch_chain)

print(chain.invoke({'text': 'This is a worst phone'}))

chain.get_graph().print_ascii()