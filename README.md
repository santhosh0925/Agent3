# 🤖 AI Multi-Tool Agent using LangChain + Ollama + Streamlit

An AI agent built using LangChain, Ollama, LangGraph memory, and Streamlit that can:

- 🌦️ Check real-time weather
- 📰 Fetch latest news
- 🍳 Suggest recipes
- 🧠 Maintain conversation memory
- 💬 Provide chat-based interaction

This project demonstrates:
- Tool Calling
- Agentic AI Workflow
- Local LLM Integration
- Memory Management
- API Integration
- Streamlit Deployment

---

# 📌 Features

## ✅ AI Agent
Uses `LangChain Agent` with:
- Tool selection
- Decision making
- Memory
- Prompt-based control

## ✅ Tools Included

| Tool | Purpose |
|---|---|
| check_weather | Get live weather |
| get_news | Fetch latest news |
| get_recipe | Get cooking recipes |

---

# 🏗️ Architecture

```text
                ┌────────────────────┐
                │   Streamlit UI     │
                │  (Frontend Chat)   │
                └─────────┬──────────┘
                          │ User Query
                          ▼
                ┌────────────────────┐
                │   LangChain Agent  │
                │  create_agent()    │
                └─────────┬──────────┘
                          │
             ┌────────────┼────────────┐
             │            │            │
             ▼            ▼            ▼
      ┌──────────┐ ┌──────────┐ ┌──────────┐
      │ Weather  │ │  News    │ │ Recipe   │
      │ Tool API │ │ Tool API │ │ Tool API │
      └──────────┘ └──────────┘ └──────────┘
             │            │            │
             └────────────┼────────────┘
                          ▼
                ┌────────────────────┐
                │   Ollama LLM       │
                │ llama3.1:latest    │
                └────────────────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ LangGraph Memory   │
                │ InMemorySaver()    │
                └────────────────────┘
