import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

# Create Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an expert language detector and translator.

Your tasks:
1. Detect the input language.
2. Display the detected language.
3. Translate the text into the target language.
4. Return the output in the following format.

Detected Language:
<language>

Translated Text:
<translation>
"""
    ),
    (
        "human",
        """
Text:
{text}

Target Language:
{target_language}
"""
    )
])

# Create Chain
chain = prompt | llm

print("=" * 50)
print("Language Detection & Translation")
print("=" * 50)

text = input("Enter text: ")
target_language = input("Translate to: ")

response = chain.invoke(
    {
        "text": text,
        "target_language": target_language
    }
)

print("\nResult\n")
print(response.content)