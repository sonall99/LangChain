from langchain_core.prompts import PromptTemplate           #for single turn reply
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="models/gemini-2.5-flash")


template = PromptTemplate(
    template='Greet {name} person in 5 different languages.',
    input_variables=['name']
)

prompt = template.invoke({'name':'Sonal'})

result=model.invoke(prompt)
print(result.content)

