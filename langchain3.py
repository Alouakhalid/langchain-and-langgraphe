import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

from langchain_ollama import ChatOllama
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.tools import create_retriever_tool
from langchain.agents import create_agent

model = ChatOllama(model="qwen2.5:7b-instruct" , temperature=0.7)

embeddings = OllamaEmbeddings(model="qwen2.5:7b-instruct")
texts = ["Hello, how are you?", "I'm fine, thank you."]

vectorstore = FAISS.from_texts(texts, embedding=embeddings)

query = "How are you?"

results = vectorstore.similarity_search(query)

retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

retriever_tool = create_retriever_tool(retriever , "retriever_tool" , "Retrieves relevant documents from the vectorstore")

agent = create_agent(
    model=model,
    tools=[retriever_tool],
    system_prompt="You are a helpful assistant."
)

response = agent.invoke({"input": query})
print("Agent Response:", response)