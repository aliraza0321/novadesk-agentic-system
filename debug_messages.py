from agent import build_agent

agent = build_agent("E101")

question = "What is my leave balance, and what is the sick leave policy?"
result = agent.invoke(
    {"messages": [{"role": "user", "content": question}]},
    config={"recursion_limit": 15},
)

for number, message in enumerate(result["messages"], start=1):
    tool_calls = getattr(message, "tool_calls", None)
    text = str(message.content).replace("\n", " ")[:160]
    print(f"{number}. [{message.type.upper()}] {text}")
    if tool_calls:
        for call in tool_calls:
            print(f"      asks for tool: {call['name']}  inputs: {call['args']}")