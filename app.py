import streamlit as st
from agent import graph  # import your agent
# (make sure your main file is named agent.py)

st.set_page_config(page_title="AI Agent", layout="centered")

st.title("🤖 Agent started")
st.write("Ask about weather, news, or recipes!")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box
user_input = st.chat_input("Type your question...")

if user_input:

    if user_input.lower().strip() in ["exit", "quit", "thank you", "bye"]:
        st.chat_message("assistant").markdown("Session ended. Refresh to restart.")
        st.stop()

    # Show user message
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # 👇 Assistant message container (important)
    with st.chat_message("assistant"):

        # 👇 This shows "Agent is executing..."
        with st.spinner("⚙️ Agent is cooking on your query..."):

            response = graph.invoke(
                {"messages": [{"role": "user", "content": user_input}]},
                config={"configurable": {"thread_id": "1"}},
            )

            answer = response["messages"][-1].content

            # Show final answer
            st.markdown(answer)

    # Save response to history
    st.session_state.messages.append({"role": "assistant", "content": answer})
