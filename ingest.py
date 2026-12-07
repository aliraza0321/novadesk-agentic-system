import shutil

import config
from rag import build_vectorstore

if config.VECTORSTORE_FOLDER.exists():
    shutil.rmtree(config.VECTORSTORE_FOLDER)
    print("Old vector database deleted")

build_vectorstore()
print("New vector database built in:", config.VECTORSTORE_FOLDER)