import streamlit as st
import os
import tempfile
from tools.parse_document import parse_pdf, parse_docx, chunk_text
from tools.generate_test_plan import full_test_plan_flow, generate_test_plan_section
from tools.parse_brd import identify_modules, generate_test_cases, extract_detailed_requirements, detect_project_domain
from tools.search_tavily import research_module
from tools.generate_excel import generate_multi_sheet_excel
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="BRD to Test Case Agent", layout="wide")

st.title("🚀 BRD to Test Case Agentic Workflow")
st.markdown("Convert your Business Requirement Documents into structured Test Plans and Excel-based Test Cases using Groq & Tavily.")

uploaded_file = st.file_uploader("Upload BRD (PDF or DOCX)", type=["pdf", "docx"])

if uploaded_file:
    # Save to temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name

    if st.button("Generate Test Assets"):
        try:
            with st.status("Processing Document...", expanded=True) as status:
                # 1. Parsing
                st.write("Extracting text from document...")
                ext = os.path.splitext(tmp_path)[1].lower()
                if ext == ".pdf":
                    text = parse_pdf(tmp_path)
                else:
                    text = parse_docx(tmp_path)
                
                if text.startswith("Error"):
                    st.error(text)
                    st.stop()

                # 1.5 Domain Detection
                st.write("Detecting Project Domain...")
                project_domain = detect_project_domain(text)
                st.info(f"**Detected Type:** {project_domain}")

                # 2. Test Plan
                st.write("Generating Test Plan (Section by Section)...")
                test_plan = full_test_plan_flow(text, project_domain)
                st.subheader("📋 Test Plan Overview")
                st.markdown(test_plan)

                # 3. Modules
                st.write("Identifying Modules...")
                modules = identify_modules(text, project_domain)
                st.write(f"Found {len(modules)} modules: {', '.join(modules.keys())}")

                # 4. Research & Test Cases
                all_test_cases = {}
                for module_name, _ in modules.items():
                    st.write(f"Processing Module: {module_name}...")
                    # Get detailed requirements for this module specifically
                    requirements = extract_detailed_requirements(module_name, text, project_domain)
                    research = research_module(module_name)
                    test_cases = generate_test_cases(module_name, requirements, research, project_domain)
                    all_test_cases[module_name] = test_cases
                    st.write(f"✅ Generated {len(test_cases)} test cases for {module_name}")

                # 5. Export
                st.write("Creating Excel file...")
                output_filename = f"Test_Cases_{uploaded_file.name.split('.')[0]}.xlsx"
                output_path = os.path.join(tempfile.gettempdir(), output_filename)
                
                success = generate_multi_sheet_excel(all_test_cases, output_path)
                
                if success:
                    status.update(label="Complete!", state="complete", expanded=False)
                    st.success("Test assets generated successfully!")
                    
                    with open(output_path, "rb") as f:
                        st.download_button(
                            label="Download Test Cases Excel",
                            data=f,
                            file_name=output_filename,
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                        )
                else:
                    st.error("Failed to generate Excel file.")
                    
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
else:
    st.info("Please upload a file to get started.")

st.sidebar.title("Configuration")
st.sidebar.info("Ensure GROQ_API_KEY and TAVILY_API_KEY are set in your .env file.")
