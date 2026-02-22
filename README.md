# 🧠 LangChain & Ollama: Advanced Middleware Architecture

<div align="center">

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-black?style=for-the-badge&logo=ollama&logoColor=white)
![Architect](https://img.shields.io/badge/Architecture-Clean_Code-blueviolet?style=for-the-badge)

**A high-performance framework centered around decoupled, extensible middleware for localized LLM agents.**

</div>

---

## 🏗️ Architectural Overview

The core philosophy of this project is **request interception**. Instead of a monolithic agent, we utilize a pipeline of specialized middleware that can observe, modify, or pivot the agent's logic at any stage of the execution lifecycle.

```mermaid
graph TD
    A[User Input] --> B{Agent Gateway}
    B --> C[Summarization Middleware]
    C --> D[Dynamic Prompting]
    D --> E[Lifecycle Hooks: before_model]
    E --> F[Model Choice Middleware]
    F --> G[Ollama LLM Execution]
    G --> H[Lifecycle Hooks: after_model]
    H --> I[Tool Call Wrapper]
    I --> J[Final Response]
```

---

## � Deep Dive: Project Modules

### 1. � `Dynamic_prompt.py`
**Objective**: Context-Aware Adaptive System Instructions.
- **Core Mechanism**: Uses the `@dynamic_prompt` decorator.
- **Functionality**: Extracts `user_role` from the `runtime.context` to inject specialized system messages. 
- **Key Logic**: Switches between *Expert*, *Beginner*, and *Intermediate* personas without requiring separate agent instances.

### 2. � `Dynamic_model_chocie.py` (Fixed Logic)
**Objective**: Real-time Model Load-Balancing and Routing.
- **Core Mechanism**: Implements `wrap_model_call` middleware.
- **Functionality**: Uses `request.override(model=...)` to switch between different Ollama models (e.g., Qwen 2.5 7B vs. 14B) based on the user's role or request complexity.
- **Why it matters**: Allows for performance optimization by using smaller models for simple tasks and "big" models for complex reasoning.

### 3. 🛠️ `Middleware_Examples.py`
**Objective**: The Ultimate Middleware Demonstration.
This file serves as the reference implementation for the entire stack.
- **SummarizationMiddleware**: Configured with explicit `tokens` triggers to prevent context window overflow.
- **lifecycle hooks**: Demonstrates `before_model` and `after_model` for deep observability and logging.
- **Tool Wrapping**: Shows `wrap_tool_call` as a safety layer for external API interactions (error handling and logging).

### 4. 🔗 `langchain3.py`
**Objective**: Foundation and Verification.
- Handles the initial integration of **Ollama Embeddings** and **FAISS Vectorstores**.
- Implements the base `create_agent` logic used throughout the project.

---

## ⚙️ Technical Implementation Details

### Context Passing Strategy
Unlike standard LangChain chains, we pass a strongly-typed `Context` object as a keyword argument during invocation:
```python
agent.invoke(
    {"messages": [HumanMessage(content="...")]},
    context=Context(user_role="expert")
)
```

### Middleware Chaining
Middleware are executed in the order they are defined in the `middleware` list. 
1. **System Modifiers** (Summarization/Prompts)
2. **Observability** (Logging Hooks)
3. **Execution Wrappers** (Model/Tool Wraps)

---

## ⚡ Quick Setup

```bash
# Pull the base model
ollama pull qwen2.5:7b-instruct

# Install core stack
pip install langchain-ollama langchain-core langchain-community langgraph faiss-cpu
```

---

<div align="center">
    <sub>Developed for Advanced AI Agent Research</sub>
</div>
