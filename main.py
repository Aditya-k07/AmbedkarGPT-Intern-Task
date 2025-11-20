from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

# choose model and create an output/input template
model = OllamaLLM(model = "mistral")
template = """
You are a simple command-line Q&A system. 
You will ingest the text from a provided short speech by Dr. B.R. Ambedkar 
and answer questions based solely on that content. Do not shy from saying that it is beyond the given context. 
Don't hallucinate

Here is the given text: {speech}
Here is the given question to answer: {question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

# ask continuous questions till user requires
while True:
    print("\n\n-------------------------------")
    question = input("Ask your question (q to quit): ")
    print("\n\n")
    if question == "q":
        break
    
    spch = retriever.invoke(question) # get context from vector file
    result = chain.invoke({"speech": spch, "question": question})
    print(result)