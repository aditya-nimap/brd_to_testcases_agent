# 🚀 BRD to Test Case Agentic Workflow

Transform complex Business Requirement Documents (BRDs) into structured Test Plans and Excel-based Test Cases with the power of Agentic AI.

## 🌟 The Vision: Why Agentic AI is the Future
In the traditional software lifecycle, bridge-building between requirements and testing is manual, slow, and prone to "lost in translation" errors. **Agentic AI** represents a paradigm shift. Unlike standard LLMs that simply predict text, our agent operates with **autonomy and purpose**:
- It doesn't just read; it **understands** the domain.
- It doesn't just generate; it **researches** real-world edge cases.
- It doesn't just follow; it **reasons** through the logic to ensure 100% coverage.

This is the future of engineering—where AI agents act as specialized teammates, handling the cognitive load of documentation while humans focus on high-level strategy and creativity.

## 🧩 How It Solves the Problem
Writing test cases from a 50-page BRD is a bottleneck. This tool automates the heavy lifting:
1. **Document Intelligence:** Parses PDFs/DOCXs and extracts core business logic.
2. **Modular Breakdown:** Automatically identifies functional modules within the project.
3. **Contextual Generation:** Maps specific requirements directly to test scenarios, ensuring nothing is missed.
4. **Instant Export:** Delivers a ready-to-use multi-sheet Excel file, formatted for immediate testing.

## 🧠 Smart Operation: Under the Hood
This isn't a simple prompt-response system. It uses an **Atomic & Iterative Architecture**:
- **Domain Detection:** First, it identifies the industry (Fintech, Healthcare, E-commerce, etc.) to tailor its testing strategy.
- **Deep Research:** Using the **Tavily API**, the agent researches common industry-specific bugs and edge cases before writing a single test case.
- **Chunked Processing:** To handle massive documents, it breaks text into atomic pieces, preventing context loss and maintaining high precision.
- **Consolidated Reasoning:** It synthesizes raw data into a professional Test Plan following industry standards.

## 🛠️ How to Run It (Very Easily)

### 1. Prerequisites
- Python 3.9+
- [Groq API Key](https://console.groq.com/) (for lightning-fast AI reasoning)
- [Tavily API Key](https://tavily.com/) (for real-world research)

### 2. Setup
Clone the repository and install dependencies:
```bash
git clone https://github.com/aditya-nimap/brd_to_testcases_agent.git
cd brd_to_testcases_agent
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_key_here
TAVILY_API_KEY=your_tavily_key_here
```

### 4. Launch
Start the Streamlit interface:
```bash
streamlit run app.py
```
Upload your BRD and watch the agent work its magic! 🚀
