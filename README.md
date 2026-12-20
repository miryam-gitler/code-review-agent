# Smart C Code Review Agent

An AI-powered Code Review Agent built with Python, the Google Gemini API (google-genai), and Streamlit. It uses Function Calling to autonomously read C source files, run real static compilation checks via gcc, and generate structured Markdown review reports.

## Architecture
- app.py: Web-based GUI built with Streamlit for uploading .c files, previewing code, viewing the formatted review report, and downloading it as Markdown.
- main.py: Command-line interface (CLI) entry point for running reviews directly from the terminal.
- tools.py: Modular toolset exposed to the Gemini agent via Function Calling:
  - read_code_file(file_path): Reads local source code.
  - compile_check_c(file_path): Runs gcc -Wall -Wextra -fsyntax-only to capture real compiler errors and warnings.
  - save_report(filename, content): Saves the generated review report to a Markdown file.

## Setup & Usage
1. Create and activate a virtual environment:
   python3 -m venv venv
   source venv/bin/activate
2. Install dependencies:
   pip install -r requirements.txt
3. Create a .env file in the project root with your key:
   GEMINI_API_KEY=your_api_key_here
4. Run the Streamlit Web App:
   streamlit run app.py
   (Or run via CLI: python main.py path/to/file.c)

<img width="1710" height="559" alt="image" src="https://github.com/user-attachments/assets/88c914e1-b2c5-493b-a02b-5023735094fb" />
