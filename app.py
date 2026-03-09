import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"), override=True)

st.set_page_config(page_title="Sports Agent", page_icon="🏆", layout="centered")
st.title("🏆 Sports Expert Chatbot")
st.caption("Powered by Strands Agents + Claude | Ask about Cricket 🏏, Football ⚽, Chess ♟️, or Basketball 🏀")

# Check API key
if not os.getenv("ANTHROPIC_API_KEY"):
    st.error("⚠️ ANTHROPIC_API_KEY not set. Add it to a .env file in this folder.")
    st.code("ANTHROPIC_API_KEY=sk-ant-your-key-here", language="bash")
    st.stop()

# Lazy-load router so we don't import strands until API key is confirmed
@st.cache_resource
def get_router():
    from agents.router import create_router
    return create_router()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if prompt := st.chat_input("Ask me about Cricket, Football, Chess, or Basketball..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get response from router
    with st.chat_message("assistant"):
        with st.spinner("Routing to the right expert..."):
            try:
                from agents.router import trace_log
                trace_log.clear()

                router = get_router()
                response = str(router(prompt))
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})

                # Show agent trace
                if trace_log:
                    with st.expander("🔍 Agent Trace", expanded=False):
                        for entry in trace_log:
                            if entry["event"] == "tool_called":
                                st.markdown(f"**Router → `{entry['tool']}`**")
                                if entry["input"]:
                                    st.json(entry["input"])
                            elif entry["event"] == "tool_result":
                                st.markdown(f"**`{entry['tool']}` returned** — status: `{entry['status']}`")
            except Exception as e:
                error_msg = f"❌ Error: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
