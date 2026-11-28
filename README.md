# 🧠 My Generative AI Learning Journey

> Learning Generative AI by understanding concepts, writing code, experimenting, and building real AI applications.

Welcome to my **Generative AI learning repository!** 🚀

This repository is where I document my journey into Generative AI. I'm learning how AI applications work, how Large Language Models understand prompts, how to connect models with Python, and how to turn AI responses into useful applications.

Instead of just learning theory, I'm trying to understand every concept by implementing it and building projects.

---

# 🧩 What I'm Learning

## 1️⃣ Generative AI

Generative AI is a type of artificial intelligence that can generate new content such as text, images, code, audio, and more.

I'm learning how Generative AI works and how it can be used to build intelligent applications that solve real-world problems.

---

## 2️⃣ Large Language Models (LLMs)

LLMs are AI models trained on large amounts of text data that can understand and generate human-like text.

I'm learning:

- What LLMs are
- How LLMs interact with users
- How AI models generate responses
- How to send input to an AI model
- How to receive responses from a model
- How LLMs are used in AI applications

---

## 3️⃣ Chat Models

Chat models are AI models designed to interact through conversations.

I'm learning how to:

- Connect Python applications with chat models
- Send messages to models
- Receive AI responses
- Configure models
- Work with different AI providers

---

## 4️⃣ APIs

An API allows different applications or services to communicate with each other.

I'm learning how APIs help Python applications connect with AI models and use their capabilities.

Topics I've explored:

- API integration
- API keys
- Model access
- Sending requests to AI services
- Receiving model responses
- Environment variables
- Securely managing API credentials

---

## 5️⃣ Prompt Engineering ✍️

Prompt engineering is the process of writing instructions that help an AI model understand what we want and produce better responses.

I'm learning:

- How to write effective prompts
- How to give clear instructions
- How to provide context
- How to control AI responses
- System prompts
- Human messages
- Prompt structure
- Structured instructions

---

## 6️⃣ LangChain 🔗

LangChain is a framework that helps developers build applications powered by Large Language Models.

I'm learning how LangChain connects different components of an AI application.

Concepts explored:

- Introduction to LangChain
- LangChain components
- Chat models
- Prompt templates
- Model integration
- Prompt invocation
- Model invocation
- Output parsing
- Building AI workflows

---

## 7️⃣ Prompt Templates

Prompt templates help create reusable prompts.

Instead of writing the same prompt repeatedly, we create a template and insert different inputs whenever required.

For example:

```python
template = "Tell me about {topic}"
```

If the topic is Python, the final prompt becomes:

```text
Tell me about Python
```

I'm learning how dynamic prompts make AI applications flexible and reusable.

---

## 8️⃣ ChatPromptTemplate

`ChatPromptTemplate` helps create structured prompts for chat-based AI models.

It allows us to define different types of messages, such as:

- System Messages
- Human Messages

Example:

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant."),
    ("human", "{question}")
])
```

This helps separate AI instructions from user input.

---

## 9️⃣ System Message & Human Message

### System Message

The system message defines the AI's role, behavior, and instructions.

Example:

```text
You are an intelligent information extraction assistant.
```

### Human Message

The human message contains the actual input provided by the user.

Example:

```text
My name is Rahul and I am 22 years old.
```

Understanding the difference helps us control how an AI application behaves.

---

## 🔟 Model Invocation

`model.invoke()` is used to send a prompt or message to the AI model and receive its response.

Example:

```python
response = model.invoke(prompt)
```

In simple words:

**Input → AI Model → Response**

---

## 1️⃣1️⃣ Prompt Invocation

`prompt.invoke()` is used to fill the variables inside a prompt template.

Example:

```python
final_prompt = prompt.invoke({
    "question": "What is Generative AI?"
})
```

It creates the final prompt that will be sent to the model.

---

## 1️⃣2️⃣ Groq API ⚡

I'm learning how to connect Python applications with AI models using Groq.

Topics explored:

- API integration
- ChatGroq
- Model selection
- Temperature
- Sending prompts
- Receiving AI responses
- Using AI models in Python applications

Example:

```python
from langchain_groq import ChatGroq

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)
```

---

## 1️⃣3️⃣ Temperature

Temperature controls the randomness of an AI model's responses.

- Lower temperature → More predictable responses
- Higher temperature → More creative and varied responses

For information extraction, a lower temperature is useful because we generally want consistent results.

---

## 1️⃣4️⃣ Pydantic 📦

Pydantic is a Python library used to define data structures and validate data.

I'm learning how to create schemas that define what information an AI application should return.

Example:

```python
from pydantic import BaseModel

class Person(BaseModel):
    name: str
    age: int
```

This schema expects:

- `name` → String
- `age` → Integer

---

## 1️⃣5️⃣ Data Types & Optional Fields

I'm learning how to define different data types inside schemas.

| Type | Meaning |
|---|---|
| `str` | Text |
| `int` | Integer |
| `float` | Decimal number |
| `bool` | True or False |
| `List[str]` | List of strings |
| `Optional[str]` | String or None |
| `Optional[int]` | Integer or None |

Example:

```python
from typing import Optional, List
from pydantic import BaseModel, Field

class Info(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    skills: List[str] = Field(default_factory=list)
```

---

## 1️⃣6️⃣ Structured Output

AI models normally generate text.

But sometimes we need information in a specific structure, such as JSON.

Structured output helps convert AI-generated responses into organized and predictable data.

For example:

```json
{
  "name": "Rahul Sharma",
  "age": 22,
  "skills": ["Python", "SQL"]
}
```

I'm learning how schemas help AI models generate structured information.

---

## 1️⃣7️⃣ Output Parsers

Output parsers help convert AI responses into a particular format.

I'm currently exploring:

### PydanticOutputParser

It helps convert the model's response into a Pydantic object according to the schema.

Example:

```python
from langchain_core.output_parsers import PydanticOutputParser

parser = PydanticOutputParser(
    pydantic_object=Info
)
```

---

## 1️⃣8️⃣ Format Instructions

`get_format_instructions()` generates instructions describing the format in which the AI should return its response.

Example:

```python
format_instructions = parser.get_format_instructions()
```

These instructions help the AI generate output according to our defined schema.

---

## 1️⃣9️⃣ Parsing AI Responses

I'm learning how to parse AI-generated responses.

```python
final_result = parser.parse(response.content)
```

This converts the AI response into a structured Python object.

---

## 2️⃣0️⃣ JSON Output

JSON is a commonly used format for storing and exchanging structured information.

I'm learning how to convert Pydantic objects into JSON.

```python
final_result.model_dump_json(indent=2)
```

This helps make AI-generated information easier to use in applications, APIs, and databases.

---

# 🔄 How My AI Application Works

Here's the basic workflow I'm learning:

```text
        👤 User Input
              ↓
       📝 Prompt Template
              ↓
       📋 Prompt Instructions
              ↓
          🤖 LLM
              ↓
       💬 AI Response
              ↓
       🔍 Output Parser
              ↓
       📦 Structured Data
              ↓
          📄 JSON
```

### In Simple Words:

1. The user provides information.
2. The prompt tells the AI what to do.
3. The AI analyzes the input.
4. The model generates a response.
5. The parser checks and structures the response.
6. The application displays the final result.

---

# 🚀 Projects I've Built

## 📌 Information Extractor

An AI-powered application that extracts useful information from paragraphs and converts it into structured data.

### Information Extracted

- 👤 Name
- 🎂 Age
- 📍 Location
- 🎓 Education
- 💻 Skills
- 💰 Expected Salary

### Technologies Used

- Python
- LangChain
- Groq API
- Pydantic
- Streamlit

### Features

- Extract information from unstructured text
- AI-powered information analysis
- Structured data generation
- Data validation using Pydantic
- JSON output
- Interactive Streamlit interface
- Custom vintage-themed UI

### Project Workflow

```text
User enters a paragraph
        ↓
LangChain Prompt Template
        ↓
Groq LLM
        ↓
AI extracts information
        ↓
Pydantic Output Parser
        ↓
Structured Information
        ↓
JSON Output
```

---

# 🛠️ Technologies & Tools

| Technology | What I'm Using It For |
|---|---|
| 🐍 Python | Building AI applications |
| 🤖 LLMs | Generating AI responses |
| 🔗 LangChain | Connecting AI application components |
| ⚡ Groq | Accessing LLMs |
| 📦 Pydantic | Data validation and schemas |
| 🖥️ Streamlit | Building interactive AI interfaces |
| 🔐 dotenv | Managing environment variables |
| 📦 uv | Python project and package management |
| 💻 VS Code | Writing and running code |
| 🌐 GitHub | Storing and documenting my learning |

---

# 📈 My Learning Progress

- [x] Introduction to Generative AI
- [x] Understanding LLMs
- [x] Chat Models
- [x] API Integration
- [x] Prompt Engineering Basics
- [x] System Messages
- [x] Human Messages
- [x] LangChain Introduction
- [x] Prompt Templates
- [x] ChatPromptTemplate
- [x] Prompt Invocation
- [x] Model Invocation
- [x] Groq API
- [x] Temperature
- [x] Pydantic
- [x] Data Types
- [x] Optional Fields
- [x] Structured Output
- [x] PydanticOutputParser
- [x] Format Instructions
- [x] Parsing AI Responses
- [x] JSON Output
- [x] Information Extractor Project
- [x] Streamlit UI
- [x] Custom CSS Styling

---

# 🎯 What I Want to Learn Next

My learning journey is ongoing. Some of the topics I plan to explore next include:

- [ ] Chains
- [ ] Runnables
- [ ] Document Loaders
- [ ] Text Splitters
- [ ] Embeddings
- [ ] Vector Databases
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Retrievers
- [ ] AI Agents
- [ ] Tool Calling
- [ ] Multi-Agent Systems
- [ ] Advanced AI Applications

---

# 🌱 My Learning Philosophy

I don't want to just memorize AI concepts.

I want to understand:

**What is it? → Why do we use it? → How does it work? → How can I implement it? → Where can I use it?**

Every concept I learn, every error I solve, and every project I build becomes part of this journey.

This repository is my personal learning space for exploring, experimenting, building, and growing in Generative AI.

---

## 👩‍💻 About Me

**Harishama Chaurasia**

🎓 B.Tech Student | AIML  
🤖 Exploring Generative AI  
💻 Learning by Building  
🚀 Aspiring AI Developer

---

⭐ This repository is continuously evolving as I learn new concepts and build more AI-powered applications.
