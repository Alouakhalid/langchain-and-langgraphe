from dataclasses import dataclass
from langchain_community.tools import tool
from langchain.tools import ToolRuntime
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

checkpoint = InMemorySaver()

@dataclass
class Context:
    user_id: str

@dataclass
class ResponseFormat:
    summary: str
    temp_C: float
    temp_F: float
    humidity: float

@tool("get_weather_1", description="Get the weather in a given location", return_direct=False)
def get_weather_1(location: str) -> dict:
    return {
        "summary": "Sunny",
        "temp_C": 25.0,
        "temp_F": 77.0,
        "humidity": 40.0
    }

@tool("locate_user", description="Look up the user's location", return_direct=False)
def locate_user(runtime: ToolRuntime[Context]) -> str:
    match runtime.context.user_id:
        case "1":
            return "New York"
        case "2":
            return "Los Angeles"
        case _:
            return "Unknown"

model = init_chat_model(
    model="qwen2.5:7b-instruct",
    model_provider="ollama",
    temperature=0.7,
    tools=[get_weather_1, locate_user],
    system_prompt="You are a helpful assistant that can get the weather in a given location.",
    response_format=ResponseFormat,
    checkpoint=checkpoint
)

agent = create_agent(
    model=model,
    tools=[get_weather_1, locate_user],
    system_prompt="You are a helpful assistant that can get the weather in a given location."
)

context = Context(user_id="2")

response = agent.invoke({
    "messages": [
        {"role": "user", "content": "What is the weather in New York?"}
    ],
    "context": context
})

print("Structured Response:", response)
print("Assistant says:", response["messages"][-1].content)

direct_response = model.invoke([
    HumanMessage(content="Hello, how are you?"),
    AIMessage(content="I'm fine, thank you!"),
    SystemMessage(content="You are a helpful assistant.")
])

print("Direct Chat Response:", direct_response.content)

