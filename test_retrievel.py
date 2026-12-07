import config  # noqa: F401
from rag import get_retriever

questions = [
    "What is the sick leave policy?",
    "VPN is not connecting, what should I do?",
    "How much is the learning budget?",
    "What is the stock option policy?",
]

retriever = get_retriever()

for question in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", question)
    results = retriever.invoke(question)
    for number, doc in enumerate(results, start=1):
        preview = doc.page_content[:150].replace("\n", " ")
        print(f"  {number}. [{doc.metadata['source']}] {preview}...")