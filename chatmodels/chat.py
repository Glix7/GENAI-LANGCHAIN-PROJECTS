from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace

load_dotenv()

model = ChatHuggingFace(
    model="",
    max_tokens=20,
    timeout=60,
    max_retries=3,
    temperature=1.2
)

response = model.invoke("write a poem about the beauty of nature")
print(response.content)

# I HAVENT USED OPENAI BECAUSE IT WAS PAID
# I haven  used mistral becasue it was paid and giving error
# And we can run a model with the help of API or locally like installing the whole model and running it locally.
# And in this models also we can use like in 2 ways through chat_init and langchain library.
