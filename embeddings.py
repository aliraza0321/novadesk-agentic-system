import config  # loads settings and the network fix first  # noqa: F401
from fastembed import TextEmbedding
from langchain_core.embeddings import Embeddings


class LocalEmbeddings(Embeddings):
    """Our own embedding class that LangChain accepts."""

    def __init__(self, model_name=config.EMBED_MODEL):
        self.model = TextEmbedding(model_name=model_name)

    def embed_documents(self, texts):
        return [vector.tolist() for vector in self.model.embed(texts)]

    def embed_query(self, text):
        return self.embed_documents([text])[0]


def get_embeddings():
    return LocalEmbeddings()