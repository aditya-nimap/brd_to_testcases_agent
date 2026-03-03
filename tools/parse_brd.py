import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")
    return Groq(api_key=api_key)

def generate_test_cases(module_name, module_requirements, research_context, project_domain="Software Project"):
    client = get_groq_client()
    
    prompt = f"""
    You are a Senior QA Engineer. 
    PROJECT TYPE: {project_domain}
    MODULE: {module_name}
    
    INSTRUCTIONS:
    Generate a set of high-quality, professional test cases tailored for a {project_domain}.
    
    REQUIREMENTS:
    {module_requirements[:2000]}
    
    RESEARCH CONTEXT (Common Bugs/Edge Cases for this type of module):
    {research_context[:1000]}
    
    INSTRUCTIONS:
    1. Include a mix of Positive (Happy Path), Negative (Error Handling), and Boundary Value scenarios.
    2. Ensure steps are clear, sequential, and logical.
    3. Expected results must be specific (e.g., 'Error message "Invalid ID" is displayed' instead of 'Error occurs').
    4. Use the research context to add 2-3 "Smart" test cases that catch common industry bugs for this module.
    
    COLUMNS: 
    - Test Case ID (Format: TC_{module_name.replace(' ', '_')}_001)
    - Description
    - Test Steps (Numbered)
    - Expected Result
    - Actual Status (Leave empty)
    - Status (Leave empty)
    
    OUTPUT: Valid JSON list of objects.
    """
    
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant", # Updated from decommissioned llama3-8b-8192
        messages=[
            {"role": "system", "content": "You are a professional QA architect specialized in comprehensive test coverage. Output ONLY valid JSON."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4,
        response_format={ "type": "json_object" }
    )
    
    content = completion.choices[0].message.content
    try:
        data = json.loads(content)
        # Handle different potential JSON structures from the LLM
        if isinstance(data, dict):
            for val in data.values():
                if isinstance(val, list): return val
        return data if isinstance(data, list) else []
    except:
        return []

def detect_project_domain(brd_content):
    """Detect the core nature of the project (e.g., Voice AI, Web App, Mobile)."""
    client = get_groq_client()
    
    prompt = f"""
    Analyze the following BRD snippet and identify the CORE nature of the project.
    Is it a Web Application? A Mobile App? A Voice AI/Telephonic Agent? A Backend API?
    
    BRD SNIPPET:
    {brd_content[:3000]}
    
    OUTPUT:
    Return a single sentence describing the project type and its primary interface.
    Example: "A telephonic AI voice agent for automated customer support."
    """
    
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1
    )
    return completion.choices[0].message.content.strip()

def identify_modules(brd_content, project_domain="Software Project"):
    client = get_groq_client()
    
    prompt = f"""
    Project Type: {project_domain}
    
    Analyze the BRD text and list only the high-level functional modules for this {project_domain}. 
    
    BRD CONTENT:
    {brd_content[:4000]}
    
    OUTPUT FORMAT:
    Provide a JSON object where keys are Module Names and values are short descriptions of what that module does.
    {{ "Module Name": "Description" }}
    """
    
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        response_format={ "type": "json_object" }
    )
    return json.loads(completion.choices[0].message.content)

def extract_detailed_requirements(module_name, brd_content, project_domain="Software Project"):
    """Atomic step: Extract requirements for JUST ONE module."""
    client = get_groq_client()
    prompt = f"""
    Project Type: {project_domain}
    Module: {module_name}
    
    Extract all functional requirements for the module '{module_name}' from the following text, keeping in mind it is for a {project_domain}:
    
    BRD TEXT:
    {brd_content[:4000]}
    """
    
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    return completion.choices[0].message.content
