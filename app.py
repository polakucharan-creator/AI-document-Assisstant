from loaders.pdf_loader import load_pdf
from chunking.text_splitter import split_text
from embeddings.embedding_model import generate_embeddings,model
from vector_store.faiss_store import create_faiss_index, save_index, load_index
from vector_store.chunk_store import save_chunks, load_chunks
from retriever.retriever import retrieve_chunks
from chains.qa_chain import generate_answer

pdf_path = "documents/Employee_handbook.pdf"

file_path = "vector_store/faiss_index.bin"

chunk_path = "vector_store/chunk.pkl"

text = load_pdf(pdf_path)

chunks = split_text(text)

embeddings = generate_embeddings(chunks)

print(f"Total Chunks: {len(chunks)}")

print(f"Total Embeddings: {len(embeddings)}")

print(f"Embedding Dimension: {len(embeddings[0])}")

print(embeddings[0][:10])   # Print first 10 values

index = create_faiss_index(embeddings)

save_index(index, file_path)

#load_index(file_path)

save_chunks(chunks, chunk_path)

#load_chunks(chunk_path)


question = input("Ask a question: ")

question_embedding = model.encode(question)

retrieved_chunks = retrieve_chunks(
    index,
    question_embedding,
    chunks
)

context = "\n".join(retrieved_chunks)

answer = generate_answer(context, question)

print("\nAnswer:")
print(answer)