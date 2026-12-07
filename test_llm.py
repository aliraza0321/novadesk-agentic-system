import config
from langchain_groq import ChatGroq

llm = ChatGroq(
    model=config.LLM_MODEL,
    api_key=config.GROQ_API_KEY,
    temperature=0,
    max_retries=2,
)

reply = llm.invoke("What is the capital of Pakistan? Answer in one word.")
print(reply.content)