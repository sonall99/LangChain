from langchain_core.runnables import RunnableLambda

def count_words(text):
    return len(text.split())

runnable_word_count= RunnableLambda(count_words)

print(runnable_word_count.invoke("fjdka jfdk jvaf  vjdos"))