from dataclasses import dataclass 
from langchain.agents import create_agent 
from langchain.tools import tool
from langchain_ollama import ChatOllama 
from langchain.agents.middleware import  ModelRequest,ModelResponse, dynamic_prompt

@dataclass 
class Context:
    user_role : str 

@dynamic_prompt 
def user_role_prompt(request: ModelRequest) -> str:
    user_role = request.runtime.context.user_role
    prompt = """
    you are helpful assistant 
    """
    match user_role:
        case 'expert':
            return prompt + "You are an expert in your field."
        case 'beginner':
            return prompt + "You are a beginner in your field."
        case 'intermediate':
            return prompt + "You are an intermediate in your field."
        case _:
            return prompt + "You are a helpful assistant."
    

agent = create_agent(
    model=ChatOllama(model="qwen2.5:7b-instruct" , temperature=0.7),
    tools=[],
    middleware=[user_role_prompt],
    context_schema=Context
)

response = agent.invoke(
    {"input": "Hello, how are you?"},
    context=Context(user_role="expert")
)
print("Agent Response:", response)