import os
import tempfile
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import read_code_file, compile_check_c, compile_check_ts, save_report

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="Code Review Agent", page_icon="🤖", layout="wide")

st.title("🤖 Smart Code Review Agent")
st.write(
    "Upload a C (`.c`) or TypeScript/React (`.ts`, `.tsx`) file. "
    "The AI agent will read it, run real static checks (`gcc` or `tsc --noEmit`), "
    "and generate a structured review report."
)

if not api_key:
    st.error("GEMINI_API_KEY not found in .env file!")
    st.stop()

uploaded_file = st.file_uploader("Choose a source file", type=["c", "ts", "tsx"])

if uploaded_file is not None:
    ext = Path(uploaded_file.name).suffix.lower()
    is_ts = ext in (".ts", ".tsx")
    lang_label = "TypeScript / React" if is_ts else "C"
    code_lang = "tsx" if ext == ".tsx" else ("typescript" if ext == ".ts" else "c")
    check_tool = compile_check_ts if is_ts else compile_check_c
    check_tool_name = "compile_check_ts" if is_ts else "compile_check_c"
    spinner_tool = "tsc --noEmit" if is_ts else "gcc"
    focus_area = (
        "Type safety, React hooks/state/rendering patterns (if applicable), and edge cases"
        if is_ts
        else "Memory safety & edge cases"
    )

    st.subheader(f"📄 Preview: `{uploaded_file.name}` ({lang_label})")
    code_content = uploaded_file.getvalue().decode("utf-8", errors="replace")
    with st.expander("View source code", expanded=False):
        st.code(code_content, language=code_lang)

    if st.button("🚀 Run Code Review", type="primary"):
        with tempfile.NamedTemporaryFile(delete=False, suffix=ext, mode="w", encoding="utf-8") as tmp:
            tmp.write(code_content)
            tmp_path = tmp.name

        try:
            with st.spinner(f"Agent is reading the file, running {spinner_tool}, and analyzing..."):
                client = genai.Client(api_key=api_key)
                agent_tools = [read_code_file, check_tool, save_report]

                prompt = f"""
You are a Senior Software Engineer and Code Review Agent.
Review the {lang_label} source file located at: {tmp_path}
(Its original filename is: {uploaded_file.name})

Follow these steps using your tools:
1. Read the file using `read_code_file`.
2. Run a real static/compiler check using `{check_tool_name}`.
3. Analyze the code for:
  - Compiler warnings/errors (if any)
  - {focus_area}
  - Readability, modularity, and time/space complexity
4. Save the full Markdown report using `save_report` to `review_report.md`.
5. Return the full, structured Markdown report in your final response.
"""
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        tools=agent_tools,
                        temperature=0.2,
                    ),
                )

            st.success("Review complete!")
            st.markdown("---")
            st.markdown(response.text)

            st.download_button(
                label="⬇️ Download Report (.md)",
                data=response.text,
                file_name=f"{uploaded_file.name}_review.md",
                mime="text/markdown",
            )
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
