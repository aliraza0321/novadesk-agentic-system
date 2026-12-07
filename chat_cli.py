from agent import ask, build_agent

EMPLOYEE_ID = "E101"  # try "E102" or "E103" to log in as someone else

agent = build_agent(EMPLOYEE_ID)
history = []

print(f"NovaDesk is ready (logged in as {EMPLOYEE_ID}). Type 'exit' to quit.")

while True:
    question = input("\nYou: ").strip()
    if question.lower() in ("exit", "quit"):
        break
    if not question:
        continue

    answer, steps = ask(agent, history, question)

    for step in steps:
        if step["type"] == "call":
            print(f"   [tool] {step['tool']}({step['args']})")
    print("NovaDesk:", answer)

    history.append({"role": "user", "content": question})
    history.append({"role": "assistant", "content": answer})
    history = history[-10:]  # keep only the last 10 messages