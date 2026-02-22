# 🧠 LangChain & Ollama Middleware Stack

<div align="center">

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-black?style=for-the-badge&logo=ollama&logoColor=white)
![Status](https://img.shields.io/badge/Status-Advanced-blueviolet?style=for-the-badge)

**A high-performance, dynamic agent architecture leveraging advanced middleware patterns and localized LLMs.**

[Features](#-features) • [Installation](#-quick-start) • [Middleware Stack](#-middleware-patterns) • [Usage](#-usage-examples)

</div>

---

## 🔥 Features

- 🏎️ **Dynamic Prompting**: System prompts that adapt based on runtime context and user roles.
- 🔄 **Model Choice Middleware**: Hot-swapping between basic and advanced models (e.g., Qwen 7B vs 14B) on the fly.
- 📝 **Auto-Summarization**: Intelligent context management that summarizes long chat history to preserve token budget.
- 🛡️ **Safe Tool Execution**: Middleware wrappers for logging and error handling around tool calls.
- 🔌 **Hook System**: Native `before_model` and `after_model` hooks for deep observability.

---

## 🚀 Quick Start

### 1. Prerequisites
- **Ollama** installed and running on your system.
- **Python 3.10+**

### 2. Setup Models
```bash
ollama pull qwen2.5:7b-instruct
```

### 3. Install Dependencies
```bash
pip install langchain-ollama langchain-core langchain-community langgraph
```

---

## 🛠️ Middleware Patterns

Explore the advanced capabilities of the stack through these specific implementations:

### 🧩 [Dynamic Prompting](file:///Users/alikhalidalikhalid/LangChain%20and%20LangGraph/Dynamic_prompt.py)
Tailors the agent's personality and instructions based on the `user_role` (Expert, Beginner, etc.) passed at runtime.

### ⚖️ [Dynamic Model Choice](file:///Users/alikhalidalikhalid/LangChain%20and%20LangGraph/Dynamic_model_chocie.py)
Intercepts model requests to route them to different LLMs based on task complexity or user permissions.

### 📚 [Comprehensive Stack](file:///Users/alikhalidalikhalid/LangChain%20and%20LangGraph/Middleware_Examples.py)
A full-stack demonstration including summarization, logging hooks, and tool call safe-wrappers.

---

## 📖 Usage Examples

### Running the Dynamic Model Choice
```python
from Dynamic_model_chocie import agent, Context
from langchain_core.messages import HumanMessage

# Invoke with specific context
response = agent.invoke(
    {"messages": [HumanMessage(content="Explain quantum entanglement.")]},
    context=Context(user_role="expert")
)
```

---

<div align="center">
    <sub>Built with ❤️ for advanced AI engineering</sub>
</div>
