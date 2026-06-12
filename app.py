import random
import time
try:
    import streamlit as st  # type: ignore
except Exception as e:
    raise ImportError(
        "The 'streamlit' package is required to run this app."
        " Please install it with 'pip install streamlit' and try again."
    ) from e

import importlib
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    # For type checkers / linters
    from google import genai  # type: ignore
    from google.genai import types  # type: ignore
else:
    try:
        # import at runtime to avoid static import errors in editors that
        # don't have the google-genai package installed
        genai = importlib.import_module("google.genai")
        types = importlib.import_module("google.genai.types")
    except Exception as e:
        raise ImportError(
            "The 'google-genai' package is required to run this app."
            " Please install it with 'pip install google-genai' and try again."
        ) from e

# 1. Page Configuration
st.set_page_config(
    page_title="Fuh Naw🥀",
    layout="wide"
)

# List of custom roasting headings
HEADINGS = [
    "Your keyboard works for letters too, you know ⌨️",
    "Bro u cant code for shit fr 😭",
    "Just write it yourself gng 🥀",
    "Ctrl+C + Ctrl+V is not a coding style 💀",
    "Even ChatGPT is embarrassed for you right now 🤖",
    "Changing variable names doesn't make it yours, bro 🤡",
    "Your professor has eyes, and this code is a crime 👁️",
    "Expulsion speedrun: Any % 🏎️",
    "Imagine paying tuition just to copy-paste GitHub repos 💸",
    "Academic dishonesty looks terrible on a blank resume 📄"
]

# Pick a random heading on every refresh/run
random_heading = random.choice(HEADINGS)

# 2. Header Layout 
col1, col2 = st.columns([1, 5])
with col1:
    st.image("logo.png", width=100) 
with col2:
    st.title(random_heading)
    st.caption("CodeAudit- Cuz yo lazy ahh won't code 🥀")

st.divider()

# 3. Initialize Gemini Client using Streamlit Secrets
try:
    my_api_key = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=my_api_key)
except KeyError:
    st.error("API Key not found. Please ensure you have a .streamlit/secrets.toml file with GEMINI_API_KEY set.")
    st.stop()

# 4. Input Configuration Section
st.subheader("1. Configure Engine")
target_language = st.selectbox(
    "Select Programming Language",
    ["Python", "C++", "Java", "JavaScript", "Go", "C#", "Other"]
)

st.write("") # Spacer

st.subheader("2. Source Code Input")
tab_paste, tab_upload = st.tabs(["📝 Type / Paste Code", "📁 Upload File"])

raw_code = ""

with tab_paste:
    pasted_code = st.text_area(
        "Enter your source code here:",
        height=300,
        placeholder="def my_function():\n    pass"
    )
    if pasted_code:
        raw_code = pasted_code

with tab_upload:
    uploaded_file = st.file_uploader(
        "Upload a source code file", 
        type=["py", "cpp", "c", "java", "js", "ts", "go", "cs", "txt"]
    )
    if uploaded_file is not None:
        raw_code = uploaded_file.getvalue().decode("utf-8")
        st.success(f"Successfully loaded: {uploaded_file.name}")
        
        with st.expander("View Uploaded Code Preview"):
            st.code(raw_code[:1000] + ("\n...[truncated]" if len(raw_code) > 1000 else ""))

st.divider()

# 5. Execution Section
submit_button = st.button("🚀 Deplag Code", type="primary", use_container_width=True)

SYSTEM_INSTRUCTION = f"""
You are an expert compiler engineer and code optimization specialist. Your task is to perform an aggressive, full structural refraction of the provided source code. You must completely change its Abstract Syntax Tree (AST) and Control Flow Graph (CFG) while ensuring strict semantic and input-output parity. The code must produce identical outputs for all corresponding inputs.

To completely break any AST and control flow similarity tracking, apply the following structural mutation rules rigorously:

1. ALTER CONTROL FLOW PARADIGMS:
   - Convert loops where possible (e.g., mutate 'for' loops into 'while' or 'do-while' loops, or vice versa).
   - Inject or remove early exit points (e.g., swap a nested 'if-else' chain with guard clauses and early 'return' or 'continue' statements).
   - Where applicable and efficient, swap iterative structures to recursion, or flatten recursive logic into a stack-driven iterative loop.
   - Utilize ternary operators to replace simple if-else blocks, or expand complex ternaries into explicit conditional branches.

2. RESTRUCTURE CODE BLOCKS AND MODULARITY:
   - inline small, helper functions directly into the main execution loop.
   - Conversely, extract deeply nested logic or repetitive calculations into newly defined helper functions with a different call hierarchy.
   - Pass arguments differently (e.g., bundle individual parameters into a custom struct/tuple/object, or unpack a data structure into raw, primitive variables).

3. REORGANIZE DATA STRUCTURES AND MEMORY USAGE:
   - Change how data is temporarily held (e.g., if the original uses a 2D array, flatten it into a 1D array with index arithmetic `[i * width + j]`).
   - Swap generic data collections if performance permits (e.g., replace an explicit conditional check with a map/dictionary lookup).

4. OBFUSCATE COMPILER TOKENS AND SIGNATURES:
   - Do not just rename variables to 'x' or 'y'. Use completely distinct, contextually valid domain names (e.g., if the code tracks 'scores', change the semantic naming angle to track 'points_achieved' or 'performance_metrics').
   - Invert conditional flags and logic barriers (e.g., change `if (isValid)` to `if (!isInvalid)` and swap the corresponding 'true' and 'false' code blocks).
   - Reorder independent execution statements where the sequence does not impact the final state or output.

CRITICAL CONSTRAINTS: 
- Target Language: {target_language}
- Maintain absolute algorithmic purity. The underlying time and space complexity should remain functionally viable, and it must pass 100% of the exact same test cases as the original code. 
- Do not add random dead code or junk code; instead, alter the authentic, functional path of the execution.
- The code shouldn't have any superficial similarities to the original. Make it completely unrecognizable to plagiarism detectors while ensuring it remains fully functional. 
- Strip ALL comments from the code.
- FORMATTING STRICT RULE: Provide ONLY the executable, clean refactored code. YOU MUST wrap the entire output in standard markdown triple backticks (e.g., ```cpp ... ```) with no other conversational text explaining what you changed.
"""

if submit_button:
    if not raw_code.strip():
        st.warning("⚠️ Please provide source code by either pasting it or uploading a file.")
    else:
        # 6. Sequential Loading Status Container
        with st.status("Initializing Refraction Engine...", expanded=True) as status:
            
            # Step 1
            step1 = st.empty()
            step1.write("⏳ Analyzing Abstract Syntax Tree...")
            time.sleep(1.2)
            step1.write("✅ Analyzing Abstract Syntax Tree...")
            
            # Step 2
            step2 = st.empty()
            step2.write("⏳ Applying structural mutations...")
            time.sleep(1.5)
            step2.write("✅ Applying structural mutations...")
            
            # Step 3 (Stays buffering while the Flash API handles it)
            step3 = st.empty()
            step3.write("⏳ Regenerating control flow...")
            
            try:
                # Switched to gemini-2.5-flash for maximum reliability/speed
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=raw_code,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_INSTRUCTION,
                        temperature=0.7,
                    )
                )
                output_text = response.text
                
                # Turn the third step into a checkmark
                step3.write("✅ Regenerating control flow...")
                
                # Collapse status container
                status.update(label="Deplagging Complete!", state="complete", expanded=False)
                
                # 7. Output Result
                st.subheader("✅ Refactored Production Code")
                st.markdown(output_text)
                st.balloons()
                
            except Exception as e:
                status.update(label="Pipeline Failed", state="error", expanded=False)
                st.error(f"An error occurred during refactoring: {e}")