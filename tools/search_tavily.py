import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

def get_tavily_client():
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise ValueError("TAVILY_API_KEY not found in .env file")
    return TavilyClient(api_key=api_key)

def research_module(module_name):
    """Search for common test scenarios and edge cases for a specific module."""
    client = get_tavily_client()
    query = f"common bugs and test case scenarios for {module_name} in software testing"
    
    try:
        response = client.search(query=query, search_depth="advanced")
        results = ""
        for result in response.get('results', []):
            results += f"- {result['title']}: {result['content']}\n"
        return results
    except Exception as e:
        return f"Error searching Tavily: {str(e)}"

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python search_tavily.py <module_name>")
    else:
        print(f"# Researching module: {sys.argv[1]}")
        # print(research_module(sys.argv[1])) # Uncomment to test
