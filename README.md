# 🤖 CodeGenie AI

An AI-powered coding assistant built using **Streamlit**, **Groq API**, and **Prompt Engineering** techniques.

CodeGenie AI helps users generate, explain, debug, and optimize code through an interactive web interface powered by Large Language Models (LLMs).

---

## 📖 Table of Contents

- [Project Overview](#-project-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [System Workflow](#-system-workflow)
- [Screenshots](#-screenshots)
- [Installation & Setup](#-installation--setup)
- [Future Enhancements](#-future-enhancements)
- [Learning Outcomes](#-learning-outcomes)
- [Author](#-author)

---

## 🎯 Project Overview

CodeGenie AI is a prompt-engineering-based coding assistant designed to help programmers and students perform common coding tasks efficiently.

The application allows users to:

- Generate code from natural language prompts
- Explain existing code
- Debug errors and suggest fixes
- Optimize code for better performance

---

 ✨ Features

 🚀 Code Generation
Generate code snippets and complete programs from user prompts.

 📖 Code Explanation
Receive beginner-friendly explanations of code.

 🐞 Code Debugging
Identify bugs and obtain corrected solutions.

 ⚡ Code Optimization
Improve efficiency and readability of existing code.

 💬 Interactive Interface
Simple and responsive UI built using Streamlit.

---

 🛠️ Tech Stack

|     Component         |      Technology        |
|-----------------------|------------------------|
|      Language         |        Python          |
|      Frontend         |       Streamlit        |
|     AI Provider       |         Groq           |
|      LLM Model        | Llama 3.3 70B Versatile|
| Environment Variables |      Python Dotenv     |
|    Version Control    |       Git & GitHub     |
|        IDE            |    Visual Studio Code  |

---

## 📂 Project Structure

```text
CodeGenieAI/
│
├── app.py
├── prompts.py
├── history.py
├── requirements.txt
├── .env
│
├── screenshots/
│   ├── homepage.png
│   ├── generate.png
│   ├── explain.png
│   ├── debug.png
│   └── optimize.png
│
└── README.md
```

---

## 🔄 System Workflow

```text
User Query
    │
    ▼
Streamlit Interface
    │
    ▼
Prompt Engineering Layer
    │
    ▼
Groq API
    │
    ▼
Llama 3.3 Model
    │
    ▼
Generated Response
    │
    ▼
User Output
```

---

## 📷 Screenshots

### 🏠 Home Page

![Home Page](screenshots/homepage.png.png)

---

### 🚀 Code Generation

![Code Generation](screenshots/generate.png.png)
![Code Generation2](screenshots/generate2.png.png)
---

### 📖 Code Explanation

![Code Explanation](screenshots/explain.png.png)
![Code Explanation2](screenshots/explain2.png.png)
![Code Explanation3](screenshots/explain3.png.png)
![Code Explanation4](screenshots/explain4.png.png)



---

### 🐞 Code Debugging

![Code Debugging](screenshots/debug.png.png)
![Code Debugging2](screenshots/debug2.png.png)
---

### ⚡ Code Optimization

![Code Optimization](screenshots/optimize.png)
(screenshots/optimize2.png)

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/syednafisa/CodeGenie-AI.git
```

### 2️⃣ Move Into Project Directory

```bash
cd CodeGenie-AI
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Create Environment File

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

### 5️⃣ Run Application

```bash
streamlit run app.py
```

---

## 🎯 Future Enhancements

- Chat History Support
- Multiple Solution Generation
- Export Responses
- File Upload Support
- Syntax Highlighting
- Multi-Language Code Support
- Dark/Light Theme Toggle

---

## 📚 Learning Outcomes

Through this project, the following concepts were explored:

- Prompt Engineering
- API Integration
- Streamlit Development
- LLM-based Applications
- Environment Variable Management
- Git & GitHub Workflow

---

## 📊 Project Status

✅ Completed

Current Version: **v1.0**

---

## 👩‍💻 Author

### Nafisa Syed

Prompt Engineering Internship Project

GitHub: https://github.com/syednafisa

---
⭐ If you found this project useful, consider starring the repository.
