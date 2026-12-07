import config
from langchain.tools import tool
from langchain_groq import ChatGroq


@tool
def add(a: int, b: int) -> int:
    """Add two whole numbers."""
    return a + b


llm = ChatGroq(model=config.LLM_MODEL, api_key=config.GROQ_API_KEY, temperature=0)
llm_with_tools = llm.bind_tools([add])

reply = llm_with_tools.invoke("What is 21 plus 34?")
print("Text answer      :", repr(reply.content))
print("Tool calls asked :", reply.tool_calls)

# The model only ASKED. Now WE run the tool.
for call in reply.tool_calls:
    result = add.invoke(call["args"])
    print("We ran the tool  :", call["name"], call["args"], "->", result)

print("\n--- A question that needs no tool ---")
reply2 = llm_with_tools.invoke("Tell me a one-line joke about computers.")
print("Text answer      :", reply2.content)
print("Tool calls asked :", reply2.tool_calls)