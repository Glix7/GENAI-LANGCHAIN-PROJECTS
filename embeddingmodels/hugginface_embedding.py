from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(

model_name = "sentence-transformers/paraphrase-MiniLM-L3-v2"
)

texts = [
    "The quick brown fox jumps over the lazy dog.",
    "A fast, dark-colored fox leaps over a sleepy canine.",
    "An agile, brown fox vaults over a lethargic dog."]


vectors = embeddings.embed_documents(texts)
print(vectors)