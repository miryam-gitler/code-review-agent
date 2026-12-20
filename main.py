import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import read_code_file, compile_check_c, save_report

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file!")

client = genai.Client(api_key=api_key)

# הגדרת הכלים שהסוכן יכול להפעיל
agent_tools = [read_code_file, compile_check_c, save_report]

def run_agent(target_file: str):
    prompt = f"""
You are a Senior Software Engineer and Code Review Agent.
Your task is to review the C source file at: {target_file}

Follow these steps using your tools:
1. Read the file using `read_code_file`.
2. Run a real syntax & warning check using `compile_check_c`.
3. Analyze the code for:
   - Compiler warnings/errors (if any)
   - Memory safety & edge cases
   - Readability, modularity, and time/space complexity
4. Save a clear, structured Markdown report using `save_report` to `review_report.md`.
5. Finally, give me a short summary in chat.
"""
    print(f"Starting Code Review Agent on: {target_file}...\n")

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=agent_tools,
            temperature=0.2,
        ),
    )

    print("\n--- Agent Final Summary ---")
    print(response.text)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_c_file>")
        sys.exit(1)
    run_agent(sys.argv[1])
