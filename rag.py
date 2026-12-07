import config  # first, so settings and the network fix are ready  # noqa: F401
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from embeddings import get_embeddings


def load_documents():
    """Read every .md file in data/docs and wrap it in a Document."""
    documents = []
    for file in sorted(config.DOCS_FOLDER.glob("*.md")):
        text = file.read_text(encoding="utf-8")
        documents.append(Document(page_content=text, metadata={"source": file.name}))
    if not documents:
        raise ValueError(f"No .md files found in {config.DOCS_FOLDER}")
    return documents


def split_documents(documents):
    """Cut documents into small overlapping chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
    )
    return splitter.split_documents(documents)


def build_vectorstore():
    """Load, cut, embed and store all documents in Chroma."""
    documents = load_documents()
    chunks = split_documents(documents)
    print(f"Loaded {len(documents)} documents, created {len(chunks)} chunks")
    return Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        persist_directory=str(config.VECTORSTORE_FOLDER),
    )


def get_vectorstore():
    """Open the saved database, or build it if it does not exist yet."""
    if config.VECTORSTORE_FOLDER.exists():
        return Chroma(
            persist_directory=str(config.VECTORSTORE_FOLDER),
            embedding_function=get_embeddings(),
        )
    return build_vectorstore()


def get_retriever():
    """Return the search function (gives the TOP_K closest chunks)."""
    return get_vectorstore().as_retriever(search_kwargs={"k": config.TOP_K})