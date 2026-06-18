from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")
response = model.generate_content("Hello Gemini")
print(response.text)

chunks = []
index = None


def create_vector_store(text):
    global chunks, index

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_text(text)

    embeddings = model.encode(chunks)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(np.array(embeddings))


def ask_rag(question):

    query_embedding = model.encode([question])

    D, I = index.search(
        np.array(query_embedding),
        3
    )

    context = ""

    for idx in I[0]:
        context += chunks[idx]

    prompt = f"""
    Answer only from the given context.

    Context:
    {context}

    Question:
    {question}
    """

    response = gemini.generate_content(prompt)

    return response.text


