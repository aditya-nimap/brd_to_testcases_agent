# Workflow: BRD to Test Case Generation

This workflow defines the process of converting a Business Requirement Document (BRD) into a structured Test Plan and Excel-based Test Cases using Groq AI and Tavily.

## Inputs
- **BRD File**: PDF or `.docx` format.
- **API Keys**: Groq and Tavily (configured in `.env`).

## Expected Outputs
- **Test Plan**: A high-level overview of the testing scope, strategy, and risks.
- **Test Cases Excel**: Multi-sheet workbook grouped by modules with specific columns.

## Steps

### 1. Document Extraction
- Use `tools/parse_document.py` to extract raw text from the uploaded PDF or `.docx` file.
- Clean text to remove redundant headers/footers if possible.

### 2. Test Plan Generation
- Execute `tools/generate_test_plan.py`.
- **Input**: Raw text from step 1.
- **Action**: Groq AI (Llama 3/Mixtral) analyzes the text to identify project goals, scope, out-of-scope items, and testing risks.
- **Output**: Markdown formatted Test Plan.

### 3. Module Identification & Research
- Execute `tools/parse_brd.py`.
- **Input**: Raw text and generated Test Plan.
- **Action**: Groq identifies functional modules and key requirements.
- **Action**: For each complex module, execute `tools/search_tavily.py` to research common edge cases or industry standards (e.g., "common security test cases for payment gateways").

### 4. Test Case Generation
- Execute `tools/generate_test_cases.py` (inherits logic from `parse_brd.py`).
- **Action**: Groq generates test cases for each module using the researched context.
- **Columns**: `Test Case ID`, `Description`, `Test Steps`, `Expected Result`, `Actual Status`, `Status`.

### 5. Excel Export
- Execute `tools/generate_excel.py`.
- **Input**: JSON data of modules and test cases.
- **Action**: Create an Excel file where each module is a separate sheet.

### 6. User Review (Streamlit)
- Project the Test Plan and Summary to the user in `app.py`.
- Provide a download link for the final Excel file.

## Error Handling
- **Parsing Error**: If the document format is unsupported, notify the user via the UI.
- **API Failure**: Rate limits on Groq/Tavily should trigger a retry with exponential backoff.
- **No Modules Found**: If Groq fails to identify modules, ask the user to provide manual module names.
