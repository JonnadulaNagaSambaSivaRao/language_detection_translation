<div align="center">

# 🌍 Language Detection & Translation using LangGraph

<img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python"/>
<img src="https://img.shields.io/badge/LangGraph-Workflow-green?style=for-the-badge"/>
<img src="https://img.shields.io/badge/LangChain-Framework-orange?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Groq-LLM-purple?style=for-the-badge"/>
<img src="https://img.shields.io/badge/License-MIT-red?style=for-the-badge"/>

### 🚀 Detect the input language and translate it into any target language using **LangGraph** and **Groq LLM**

</div>

---

# 📖 Overview

This project demonstrates how to build a **Language Detection and Translation Workflow** using **LangGraph**.

The application:

- 🌐 Detects the language of the input text.
- 🌍 Translates the text into any target language.
- 🔄 Executes the process step-by-step using a LangGraph workflow.
- 📊 Generates a workflow graph image automatically.
- 🤖 Uses the **Groq Llama-3.3-70B-Versatile** model.

---

# ✨ Features

✅ Detect Input Language

✅ Translate to Any Language

✅ LangGraph Workflow

✅ Step-by-Step Terminal Output

✅ Mermaid Graph Image Generation

✅ Groq LLM Integration

✅ Environment Variable Support (.env)

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|----------|
| 🐍 Python | Programming Language |
| 🧠 LangGraph | Workflow Engine |
| 🔗 LangChain | Prompt Chaining |
| ⚡ Groq API | Large Language Model |
| 🔐 dotenv | Environment Variables |

---

# 📂 Project Structure

```text
language_translation/
│
├── main.py
├── .env
├── requirements.txt
├── translation_graph.png
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/language-translation-langgraph.git

cd language-translation-langgraph
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install langgraph langchain langchain-groq python-dotenv
```

---

# 🔑 Configure API Key

Create a **.env** file.

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

# ▶️ Run the Project

```bash
python main.py
```

---

# 🖥️ Example Terminal Output

```text
==================================================
Language Detection & Translation
==================================================

Enter Text :
Hello, How are you?

Translate To :
Telugu

Step 1
Reading Input
----------------
Text : Hello, How are you?
Target : Telugu

Step 2
Detecting Language...
----------------------
Detected : English

Step 3
Translating...
----------------
Translation Completed

Step 4
Final Output
----------------

Detected Language:
English

Translated Text:
హలో, మీరు ఎలా ఉన్నారు?
```

---

# 🔄 LangGraph Workflow

```text
START
   │
   ▼
Input
   │
   ▼
Detect Language
   │
   ▼
Translate Text
   │
   ▼
Output
   │
   ▼
END
```

---

# 📊 Graph Image

The application automatically generates the workflow image.

```
translation_graph.png
```

---

# 🧠 Workflow Explanation

### 🟢 Step 1 – Input Node

- Reads the input text.
- Reads the target language.
- Sends data to the next node.

---

### 🔵 Step 2 – Detect Language

- Uses Groq LLM.
- Detects the language.
- Returns only the language name.

---

### 🟣 Step 3 – Translate

- Sends the original text.
- Sends the target language.
- Returns only the translated text.

---

### 🟠 Step 4 – Output

Displays:

- Detected Language
- Translated Text

---

# 📦 State Variables

| Variable | Description |
|----------|-------------|
| text | Input text |
| target_language | Desired translation language |
| detected_language | Language detected by LLM |
| translated_text | Final translated output |

---

# 📋 Requirements

- Python 3.10+
- LangGraph
- LangChain
- LangChain-Groq
- python-dotenv

---

# 📄 requirements.txt

```text
langgraph
langchain
langchain-groq
python-dotenv
```

---

# 🎯 Learning Objectives

This project demonstrates:

- LangGraph Fundamentals
- StateGraph
- Nodes
- Edges
- START and END Nodes
- LLM Integration
- Prompt Templates
- Graph Execution
- Workflow Visualization

---

# 🚀 Future Improvements

- 🌍 Support multiple translations at once
- 🎤 Speech-to-Text input
- 🔊 Text-to-Speech output
- 🌐 Web Interface using FastAPI or Streamlit
- 📄 File Translation (PDF, DOCX)
- 💾 Translation History

---

# 👨‍💻 Author

**Jonnadula Naga Samba Siva Rao**

Python Developer | AI & ML Enthusiast | LangChain | LangGraph | FastAPI

---

<div align="center">

### ⭐ If you found this project useful, don't forget to Star the repository!

Made with ❤️ using **Python**, **LangGraph**, and **Groq**

</div>
