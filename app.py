"""NovaDesk - Streamlit chat UI."""
import streamlit as st
import config
import internal_api
from agent import ask, build_agent

st.set_page_config(page_title="NovaDesk", page_icon="🤖", layout="centered")

HISTORY_LIMIT = 10  # how many recent messages we send back to the model

EXAMPLES = [
    ("Sick leave policy", "What is the sick leave policy?"),
    ("My leave balance", "What is my leave balance?"),
    ("Plan my leave (multi-step)",
     "I want annual leave from 2026-12-14 to 2026-12-23. Do I have enough balance and what approval do I need?"),
    ("Someone else's ticket", "What is the status of ticket T-1003?"),
    ("Fix my VPN + raise ticket",
     "My VPN is not working. What should I try? Please raise a ticket if needed."),
    ("Not in the documents", "What is the stock option policy?"),
]

# ---------- Gate 1: the model settings must exist ----------
if not config.GROQ_API_KEY or not config.LLM_MODEL:
    st.error("GROQ_API_KEY or GROQ_MODEL is missing. "
             "Add them to the .env file (local) or to Secrets (cloud).")
    st.stop()

# ---------- Gate 2: access code (only if APP_PASSWORD is set) ----------
if config.APP_PASSWORD and not st.session_state.get("authed"):
    st.title("🤖 NovaDesk")
    code = st.text_input("Access code", type="password")
    if code:
        if code == config.APP_PASSWORD:
            st.session_state.authed = True
            st.rerun()
        else:
            st.error("Wrong access code.")
    st.stop()


@st.cache_resource(show_spinner="Starting NovaDesk (first start builds the document index)...")
def get_agent(employee_id: str):
    """Build the agent once per employee and reuse it."""
    return build_agent(employee_id)


# ---------- Per-user memory ----------
st.session_state.setdefault("messages", [])      # the chat shown on screen
st.session_state.setdefault("user_count", 0)     # how many questions this session asked
st.session_state.setdefault("queued", None)      # question chosen from the example buttons
st.session_state.setdefault("employee_id", "E101")

# ---------- Sidebar ----------
with st.sidebar:
    st.header("🤖 NovaDesk")
    st.caption("Internal assistant for TechNova Corp (demo)")

    employee_id = st.selectbox(
        "Logged in as (demo login)",
        options=list(internal_api.EMPLOYEES),
        format_func=lambda eid: f"{eid} - {internal_api.EMPLOYEES[eid]['name']}",
    )
    show_steps = st.toggle("Show agent steps", value=True)

    st.markdown("**Try these:**")
    for label, question in EXAMPLES:
        if st.button(label):
            st.session_state.queued = question

    if st.button("Clear chat"):
        st.session_state.messages = []
        st.session_state.user_count = 0
        st.rerun()

# A different employee means a different chat: never show one person's chat to another
if st.session_state.employee_id != employee_id:
    st.session_state.employee_id = employee_id
    st.session_state.messages = []
    st.session_state.user_count = 0

employee = internal_api.EMPLOYEES[employee_id]
st.title("🤖 NovaDesk")
st.caption(f"{employee['name']} · {employee['department']} · TechNova Corp")


def render_steps(steps: list[dict]) -> None:
    """Show which tools the agent used (the 'thinking' of the agent)."""
    if not steps:
        return
    with st.expander(f"Agent steps ({len(steps)})"):
        for step in steps:
            if step["type"] == "call":
                st.markdown(f"**Tool call:** `{step['tool']}`")
                st.code(str(step["args"]))
            else:
                st.markdown(f"**Result from** `{step['tool']}`")
                st.code(step["output"][:800])


# ---------- Show the chat so far ----------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if show_steps and message.get("steps"):
            render_steps(message["steps"])

# ---------- New question ----------
typed = st.chat_input("Ask about HR, IT or company policy...")
prompt = typed or st.session_state.queued
st.session_state.queued = None

if prompt:
    if st.session_state.user_count >= config.MAX_USER_MESSAGES:
        st.warning(f"Demo limit reached ({config.MAX_USER_MESSAGES} questions per session). "
                   "Use 'Clear chat' in the sidebar to start again.")
    else:
        st.session_state.user_count += 1
        with st.chat_message("user"):
            st.markdown(prompt)

        history = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.messages
        ][-HISTORY_LIMIT:]

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    answer, steps = ask(get_agent(employee_id), history, prompt)
                except Exception as error:
                    print("NovaDesk error:", repr(error))  # visible in the server log only
                    answer = ("Sorry, something went wrong while answering. "
                              "Please try again in a moment. If it keeps happening, "
                              "the free API limit may be reached.")
                    steps = []
            st.markdown(answer)
            if show_steps:
                render_steps(steps)

        st.session_state.messages.append({"role": "user", "content": prompt})
        st.session_state.messages.append({"role": "assistant", "content": answer, "steps": steps})