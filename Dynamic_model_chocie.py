from dataclasses import dataclass 
from langchain.agents import create_agent 
from langchain_ollama import ChatOllama 
from langchain.agents.middleware import ModelRequest, ModelResponse, wrap_model_call
from langchain_core.messages import HumanMessage

@dataclass 
class Context:
    user_role : str 

basic_model = ChatOllama(model="qwen2.5:7b-instruct")
advanced_model = ChatOllama(model="qwen2.5:7b-instruct")

@wrap_model_call
def model_choice_middleware(request: ModelRequest, handler) -> ModelResponse:
    if request.runtime.context.user_role == "basic":
        new_request = request.override(model=basic_model)
    else:
        new_request = request.override(model=advanced_model)
    return handler(new_request)

agent = create_agent(
    model=basic_model,
    middleware=[model_choice_middleware],
    context_schema=Context
)

response = agent.invoke(
    {"messages": [HumanMessage(content="hi")]}, 
    context=Context(user_role="basic")
)
print("Agent Response:", response)
