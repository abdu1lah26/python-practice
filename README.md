# Python Practice — 5 Day Pre-Course Bootcamp

A self-directed 5-day Python practice project built before starting the **Full Stack Generative and Agentic AI** course by Hitesh Choudhary and Piyush Garg.

## Starting point

Zero Python experience. Could read code but couldn't write a single line from scratch.

## What was built

### Day 1 — Python fundamentals
- Functions with multiple return values
- Classes with methods
- Dictionary iteration
- Built a `Student` class with `grade()` and `is_topper()` methods

### Day 2 — APIs and file handling
- Real API calls using the `requests` library
- JSON file reading and parsing
- Built an `AgePredictor` class that hits a live API internally

### Day 3 — ChatHistory class
- Built a `ChatHistory` class from scratch
- Methods: `add_message()`, `get_last_n()`, `get_by_role()`, `clear()`
- Built a `Conversation` class using composition pattern (class containing another class)
- This mirrors how LangChain manages conversation memory internally

### Day 4 — CLI chatbot with Gemini API
- Integrated Google Gemini 2.5 Flash API
- Secure API key management using `.env` and `python-dotenv`
- Commands: `history`, `clear`, `quit`
- Persistent conversation history using `ChatHistory` class

### Day 5 — Memory-aware chatbot
- Fixed stateless API calls — chatbot now remembers full conversation context
- Added `conversationHistory()` method to `ChatHistory` class
- Builds a formatted conversation string sent to Gemini on every message
- Clean project structure with separate `chatbot/` module

## Tech stack

- Python 3.13
- Google Gemini API (`google-generativeai`)
- `python-dotenv`
- `requests`

## Project structure

```
python-practice/
├── .env
├── requirements.txt
├── day1.py
├── day2.py
├── day3.py
├── day4.py
└── chatbot/
    ├── __init__.py
    └── app.py
```

## How to run

```bash
# Install dependencies
pip install -r requirements.txt

# Add your Gemini API key to .env
GEMINI_API_KEY=your_key_here

# Run the chatbot
python chatbot/app.py
```

## Key learning

The `conversationHistory()` method builds a formatted string of all past messages and sends it with every new request — giving the chatbot real memory across the conversation.

## Next step

Full Stack Generative and Agentic AI course — LangChain, RAG, LangGraph, Agents, MCP.
