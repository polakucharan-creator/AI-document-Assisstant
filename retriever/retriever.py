import numpy as np


def retrieve_chunks(index, question_embedding, chunks, k=3):
    question_embedding = np.array(question_embedding).astype("float32")
    question_embedding = question_embedding.reshape(1, -1)
    distances, indices = index.search(question_embedding, k)
    retrieved_chunks = []

    for i in indices[0]:
        retrieved_chunks.append(chunks[i])

    return retrieved_chunks