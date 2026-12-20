# 🤖 Smart Code Review Agent

An AI-powered code review agent built with **Python**, **Streamlit**, and the **Google Gemini API** using **Function Calling**. It analyzes **C** (`.c`) and **TypeScript / React** (`.ts`, `.tsx`) files by running real static analysis tools (`gcc` or `tsc --noEmit`) and generating a structured Markdown review report.

## ✨ Features

- **Multi-language Static Analysis**: Automatically detects file type and runs the appropriate compiler/checker:
  - **C (`.c`)**: `gcc -Wall -Wextra -fsyntax-only`
  - **TypeScript / React (`.ts`, `.tsx`)**: `tsc --noEmit --skipLibCheck --jsx react-jsx`
- **AI-Powered Deep Review**: Uses Gemini Function Calling to read the code, execute static checks, and analyze memory/type safety, edge cases, React patterns, modularity, and time/space complexity.
- **Structured Markdown Report**: Generates a clear, organized review report with a one-click `.md` download button.
- **Interactive Web UI**: Built with Streamlit for easy file uploads and instant code previews.

## 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **Google GenAI SDK (Gemini API)**
- **gcc** (for C static analysis)
- **TypeScript Compiler (`tsc`)** (for `.ts` / `.tsx` static analysis)

## 📋 Prerequisites

Make sure you have the following installed on your machine:
- Python 3.9+
- `gcc` (for reviewing C files)
- Node.js & TypeScript (`npm install -g typescript` for reviewing `.ts` / `.tsx` files)
- A Google Gemini API key

## 🚀 Getting Started

1. **Clone the repository:**
   ```bash
   git clone https://github.com/miryam-gitler/code-review-agent.git
   cd code-review-agent
   ```

2. **Create a virtual environment and install dependencies:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Configure your API key:**
   Create a `.env` file in the root directory and add:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```
<img width="1710" height="559" alt="image" src="https://github.com/user-attachments/assets/88c914e1-b2c5-493b-a02b-5023735094fb" />
