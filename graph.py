import os
from typing import TypedDict

from dotenv import load_dotenv

from langgraph.graph import StateGraph, START, END

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)


class TranslationState(TypedDict):
    text: str
    target_language: str
    detected_language: str
    translated_text: str


# -----------------------------
# Node 1
# -----------------------------
def input_node(state: TranslationState):
    print("\nStep 1")
    print("Reading Input")
    print("----------------")
    print("Text :", state["text"])
    print("Target :", state["target_language"])
    return state


# -----------------------------
# Node 2
# -----------------------------
def detect_language(state: TranslationState):

    print("\nStep 2")
    print("Detecting Language...")
    print("----------------------")

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Detect only the language name. Return only one word."
        ),
        (
            "human",
            "{text}"
        )
    ])

    chain = prompt | llm

    response = chain.invoke(
        {
            "text": state["text"]
        }
    )

    language = response.content.strip()

    print("Detected :", language)

    return {
        "detected_language": language
    }


# -----------------------------
# Node 3
# -----------------------------
def translate_text(state: TranslationState):

    print("\nStep 3")
    print("Translating...")
    print("----------------")

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
Translate the text.

Return only translated text.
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

    chain = prompt | llm

    response = chain.invoke(
        {
            "text": state["text"],
            "target_language": state["target_language"]
        }
    )

    print("Translation Completed")

    return {
        "translated_text": response.content
    }


# -----------------------------
# Node 4
# -----------------------------
def output_node(state: TranslationState):

    print("\nStep 4")
    print("Final Output")
    print("----------------")

    print("Detected Language:")
    print(state["detected_language"])

    print()

    print("Translated Text:")
    print(state["translated_text"])

    return state


builder = StateGraph(TranslationState)

builder.add_node("Input", input_node)
builder.add_node("Detect", detect_language)
builder.add_node("Translate", translate_text)
builder.add_node("Output", output_node)

builder.add_edge(START, "Input")
builder.add_edge("Input", "Detect")
builder.add_edge("Detect", "Translate")
builder.add_edge("Translate", "Output")
builder.add_edge("Output", END)

graph = builder.compile()


# -----------------------------
# Save Graph Image
# -----------------------------
try:

    png = graph.get_graph().draw_mermaid_png()

    with open("translation_graph.png", "wb") as f:
        f.write(png)

    print("\nGraph image saved as translation_graph.png")

except Exception as e:
    print("\nGraph image could not be generated.")
    print(e)


print("=" * 50)
print("Language Detection & Translation")
print("=" * 50)

text = input("Enter Text : ")
target = input("Translate To : ")

graph.invoke(
    {
        "text": text,
        "target_language": target,
        "detected_language": "",
        "translated_text": ""
    }
)