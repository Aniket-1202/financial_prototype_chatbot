[README.md](https://github.com/user-attachments/files/30868221/README.md)
# Financial Chatbot Prototype

## Overview
This is a simple rule-based financial chatbot prototype. It demonstrates the basics of chatbot logic by mapping predefined user queries to pre-programmed responses based on sample financial data for a fictional company (TechCorp).

## How to Run
1. Ensure you have Python installed on your system.
2. Open your terminal or command prompt.
3. Navigate to the directory containing `financial_chatbot.py`.
4. Run the script using the command: `python financial_chatbot.py`

## Supported Queries
The bot will answer the following exact questions (case-insensitive):
* "What is the total revenue?"
* "How has net income changed over the last year?"
* "What are the operating expenses?"
* "What is the profit margin?"

## Technical Details
This prototype utilizes a basic Python `while` loop to maintain an active terminal session, prompting the user for input via the `input()` function. It applies a series of `if-elif-else` conditional statements to evaluate the user's string input against a hardcoded list of known queries.

## Limitations
Because this is a rudimentary rule-based system, it lacks Natural Language Processing (NLP). The user must type the question almost exactly as it is hardcoded (ignoring capitalization). Future iterations would require NLP libraries or LLM integration to understand intent rather than relying on exact string matching.
