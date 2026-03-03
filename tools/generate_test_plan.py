import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")
    return Groq(api_key=api_key)

def generate_test_plan_section(brd_content, section_name, project_domain="Software Project"):
    client = get_groq_client()
    
    prompts = {
        "Overview": f"Summarize the project goals and business purpose from this BRD for a {project_domain}.",
        "Scope": f"Identify functional/non-functional in-scope and out-of-scope items for this {project_domain}.",
        "Strategy": f"Determine the test strategy required specifically for a {project_domain}.",
        "Risks": f"Identify potential risks for this {project_domain} (e.g., latency, connectivity, voice recognition issues)."
    }
    
    prompt = f"""
    You are a Senior QA Architect specialized in {project_domain}. 
    TASK: {prompts.get(section_name, "Analyze this document section.")}
    
    BRD CONTENT:
    {brd_content[:4000]}
    
    Output ONLY valid Markdown for the section '{section_name}'.
    """
    
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant", # Updated from decommissioned llama3-8b-8192
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    return completion.choices[0].message.content

def full_test_plan_flow(brd_content, project_domain="Software Project"):
    sections = ["Overview", "Scope", "Strategy", "Risks"]
    full_plan = f"# Generated Test Plan: {project_domain}\n\n"
    for sec in sections:
        full_plan += f"## {sec}\n"
        full_plan += generate_test_plan_section(brd_content, sec, project_domain) + "\n\n"
    return full_plan

if __name__ == "__main__":
    print("# Test Plan Generation Tool (Atomic Mode) Initialized")
