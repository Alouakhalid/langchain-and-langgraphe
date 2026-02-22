from dataclasses import dataclass
from typing import Any, Callable, Union
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain.agents import create_agent
from langchain.agents.middleware import (
    ModelRequest, 
    ModelResponse, 
    ToolCallRequest,
    AgentState,
    wrap_model_call, 
    wrap_tool_call, 
    before_model, 
    after_model,
    SummarizationMiddleware,
    dynamic_prompt
)

llm = ChatOllama(model="qwen2.5:7b-instruct", temperature=0)

@dataclass
class Context:
    user_role: str

summary_middleware = SummarizationMiddleware(
    model=llm,
    trigger=("tokens", 1000)
)

@dynamic_prompt
def role_based_prompt(request: ModelRequest) -> str:
    role = request.runtime.context.user_role
    return f"You are a helpful assistant for a {role} user."

@before_model
def log_request_details(state: AgentState, runtime: Any):
    print(f"\n[BEFORE MODEL] Processing {len(state['messages'])} messages")
    return None

@after_model
def log_response_metadata(state: AgentState, runtime: Any):
    last_msg = state['messages'][-1]
    if isinstance(last_msg, AIMessage):
        print(f"[AFTER MODEL] Model responded with {len(last_msg.content)} characters")
    return None

@wrap_model_call
def custom_model_logic(request: ModelRequest, handler: Callable[[ModelRequest], ModelResponse]) -> ModelResponse:
    print(f"[WRAP MODEL] Intercepting call for model: {request.model.model}")
    response = handler(request)
    return response

@tool
def get_weather(city: str) -> str:
    """Get the current weather in a city."""
    return f"The weather in {city} is sunny."

@wrap_tool_call
def safe_tool_executor(request: ToolCallRequest, handler: Callable[[ToolCallRequest], Any]) -> Any:
    tool_name = request.tool_call["name"]
    print(f"[WRAP TOOL] Executing tool: {tool_name}")
    try:
        return handler(request)
    except Exception as e:
        return ToolMessage(content=f"Error: {e}", tool_call_id=request.tool_call["id"])

agent = create_agent(
    model=llm,
    tools=[get_weather],
    middleware=[
        summary_middleware,
        role_based_prompt,
        log_request_details,
        custom_model_logic,
        log_response_metadata,
        safe_tool_executor
    ],
    context_schema=Context
)

if __name__ == "__main__":
    print("--- Starting Agent with Comprehensive Middleware Stack ---")
    
    response = agent.invoke(
        {"messages": [HumanMessage(content="What is the weather in Cairo?")]},
        context=Context(user_role="scientist")
    )
    
    print("\nFinal Response:")
    print(response['messages'][-1].content)
