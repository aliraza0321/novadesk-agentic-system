# NovaDesk: Agentic RAG Assistant for Company HR and IT Questions

NovaDesk is a chat assistant for the employees of a fictional company (TechNova Corp). One chat box replaces searching documents and logging in to several systems. The assistant answers policy questions from internal documents, fetches live personal data from internal APIs, takes actions such as creating IT tickets, and combines several of these in one answer.

**Live demo:** https://YOUR-APP-NAME.streamlit.app (access code available on request)

![Multi-step question with agent steps](assets/demo-multi-tool.png)

## What problem it solves

Company knowledge lives in two places: **documents** (policies, guides) and **live systems** (leave balances, tickets). Employees have to find the right document, read it, log in to separate systems and combine the answers by hand. NovaDesk does this in one conversation.

| Employee asks | What NovaDesk does |
|---|---|
| What is the sick leave policy? | Searches the documents (RAG) and answers with the source file |
| What is my leave balance? | Calls the HR API for live data |
| I want leave 14 to 23 December. Enough balance? What approval? | Counts working days, reads the balance, reads the policy, and combines all three |
| My VPN is down, raise a ticket | Reads the IT guide, then creates a ticket through the IT API |

## How it works

```
Streamlit chat UI
      |  question + last 10 messages
      v
Agent (LangChain, Groq LLM, system prompt)  --- loop: think -> pick tool -> read result -> repeat
      |-- search_company_docs  -> Chroma vector database (documents embedded locally)
      |-- API tools            -> mock HR and IT systems (leave balance, tickets)
      |-- helper tools         -> today's date, working-days counter
```

- **RAG pipeline:** documents are split into chunks (600 characters, 100 overlap), embedded with a local model (BGE-small through fastembed), and stored in Chroma. The retriever returns the 4 closest chunks.
- **Agent:** an LLM in a loop with 7 tools. It decides which tools to use and in what order.
- **Explainability:** the UI shows every tool call and result in an 'Agent steps' panel.

## Security design

- Tools have **no employee ID parameter**. The logged-in employee is bound in code when the tools are built, so the model cannot choose whose data to read.
- The API layer **checks ticket ownership** and returns 'Access denied' for other employees' tickets.
- The system prompt adds a second, softer layer. Security does not depend on the prompt.
- Demo protection: access code, message limit per session, history limit and a recursion limit.

## Tech stack

Python, LangChain, Groq LLM API, Chroma, fastembed (BAAI/bge-small-en-v1.5), Streamlit, Git and GitHub, Streamlit Community Cloud.

## Run it locally

```bash
git clone https://github.com/aliraza0321/novadesk-agentic-system.git
cd novadesk-agentic-system
python -m venv venv
venv\Scripts\activate          # Windows (on Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your Groq API key and model name:

```
GROQ_API_KEY=your-key
GROQ_MODEL=a-groq-model-with-tool-calling
```

Then start the app:

```bash
streamlit run app.py
```

## Project structure

```
app.py              Streamlit chat UI
agent.py            Agent, system prompt and the ask() function
tools.py            The 7 tools (document search, HR and IT APIs, date helpers)
rag.py              Load, chunk, embed and search documents
embeddings.py       Local embedding model
internal_api.py     Mock HR and IT systems with an ownership check
config.py           Settings (.env locally, Streamlit Secrets on the cloud)
ingest.py           Rebuild the vector database
data/docs/          The three company documents
test_*.py           Test scripts (retrieval, tools, agent, security)
```

## Testing

A 10-question test plan checks tool choice, factual accuracy, refusal to invent policies and security (`test_agent.py`, `test_security.py`). Example checks: another employee's ticket must return 'Access denied', and a question that is not covered by the documents must not get an invented answer.

## Limitations

- The login is simulated with a dropdown. A real system would use single sign-on.
- HR and IT systems are mock data in memory, so new tickets reset when the app restarts.
- The message limit is per browser session; a page refresh resets it.
- Chunking is simple. There is no reranking or hybrid search yet.

## Possible improvements

Real FastAPI services and a database, streaming answers, hybrid search and reranking, automated evaluation, persistent chat history, human approval before creating tickets.

## Author

Ali Raza, Computer Science student at FAST National University, Lahore. [GitHub](https://github.com/aliraza0321) | [LinkedIn](https://www.linkedin.com/in/ali-raza-b432ab354)