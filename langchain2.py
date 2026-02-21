from langchain.chat_models import init_chat_model

model = init_chat_model(
    model="qwen2.5:7b-instruct",
    model_provider="ollama",
    temperature=0.7,
    system_prompt="You are a helpful assistant.",

)

messages = [
    {"role": "user", "content": "Hello, how are you?"},
    {"role": "assistant", "content": "I'm fine, thank you!"},
    {"role": "system", "content": "You are a helpful assistant."}
]

response = model.invoke(messages)

print("Direct Chat Response:", response.content)