import faiss
import numpy as np


def create_faiss_index(embeddings):

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index
def save_index(index, file_path):

    faiss.write_index(index, file_path)
def load_index(file_path):

    index = faiss.read_index(file_path)

    return index