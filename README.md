# AI Agent Demo - Google Gemini Flash 2.0

This is an educational example of creating an AI agent that can use tools to answer questions.

## Features

- **Calculator Tool**: Evaluates mathematical expressions
- **Stock Price Tool**: Fetches current stock prices from Yahoo Finance
- **Google Gemini Flash 2.0**: Uses Google's latest AI model for reasoning and responses

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Get Google Gemini API Key**:
   - Visit [Google AI Studio](https://ai.google.dev/)
   - Sign in with your Google account
   - Generate a new API key

3. **Set Environment Variable**:
   Create a `.env` file in the project root:
   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## Usage

Run the agent:
```bash
python agent_class.py
```

Example interactions:
- "What is 5 plus 7 divided by 2?"
- "What's the current price of Apple stock?"
- "Calculate 15 * 8 and then get the price of Microsoft stock"

## Architecture

- `Agent` class: Handles LLM communication with Gemini Flash 2.0
- `tools.py`: Contains utility functions (calculator, stock price fetcher)
- `prompt.txt`: System prompt defining tool usage instructions
- The agent iteratively uses tools to provide comprehensive answers

