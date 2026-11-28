import os
from dotenv import load_dotenv

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()

# Get Hugging Face API token
hf_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

if not hf_token:
    raise ValueError("Hugging Face API token not found in .env file")

# Initialize Hugging Face model
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct:deepinfra",
    temperature=0.7,
    max_new_tokens=1024,
    huggingfacehub_api_token=hf_token
)

model = ChatHuggingFace(llm=llm)

# Send prompt
response = model.invoke("Write a poem about the beauty of nature")

# Print response
print(response.content)