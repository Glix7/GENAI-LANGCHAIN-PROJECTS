from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-large",
    dimensions=64
)
# for one sentence we use embed_query.
vector = embeddings.embed_query("You are going to learn GenAI")

# for multiple sentences we use embed_documents.
vectors = embeddings.embed_documents[
    "You are going to learn GenAI",
    "GenAI is a powerful technology"
    "i am so good at this work"
]

print(vector)
print(vectors)