# AI Math Assistant

**By Jaime Arriola**

## Description

AI Math Assistant is an LLM-powered agent that performs mathematical operations and answers math-related questions. It uses LangChain and LangGraph to orchestrate an AI model with custom tools for addition, subtraction, multiplication, and division. The agent interprets natural language requests, selects the appropriate tools, and returns results with clear reasoning.

## What It Does

- **Math operations**: Add, subtract, multiply, and divide numbers from natural language input
- **Tool calling**: The agent automatically chooses and chains tools based on your question (e.g. "Multiply 3 by 4, then add 5")
- **Reasoning**: Explains each step and the final answer

## Setup

### Prerequisites

- Python 3.11 or later
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

### Installation

1. Clone the repository and navigate to the project directory:

   ```bash
   cd ai-math-assistant
   ```

2. Install dependencies with uv:

   ```bash
   uv sync
   ```

   Or with pip:

   ```bash
   pip install -e .
   ```

3. Create a `.env` file in the project root with your API keys:

   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

   Get a free API key at [console.groq.com](https://console.groq.com/).

## How to Run

From the project root:

```bash
uv run main.py
```

Or with pip:

```bash
python main.py
```

The default query runs a sample math problem. Edit the `query` variable in `main()` in `main.py` to ask your own questions.
