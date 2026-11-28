from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    # if we have to give the parameters inside a pipline we use pipeline_kwargs using dict.
    pipeline_kwargs=dict(       
        max_new_tokens=50,
        do_sample=False,
        repetition_penalty=1.03,
        temperature=1
    ),
)

model = ChatHuggingFace(llm=llm)


response = model.invoke("what is the current temperature in Katra?")

# Print response
print(response.content)