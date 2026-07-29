from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from config import GROQ_API_KEY

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=GROQ_API_KEY,
    temperature=0
)

prompt = ChatPromptTemplate.from_template("""
You are a helpful AI assistant.

Answer only from the provided context.

If the answer is not present in the context, say:
"I couldn't find that information in the document."

Context:
{context}

Question:
{question}

Answer:
""")

def generate_answer(context, question):

    filled_prompt = prompt.invoke({
        "context": context,
        "question": question
    })

    response = llm.invoke(filled_prompt)

    return response.content



