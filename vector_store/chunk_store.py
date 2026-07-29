import pickle


def save_chunks(chunks, chunk_path):

    with open(chunk_path, "wb") as file:

        pickle.dump(chunks, file)


def load_chunks(chunk_path):

    with open(chunk_path, "rb") as file:

        chunks = pickle.load(file)

    return chunks