# NYC Taxi Data CLI — Claude AI Tool Use

A command-line tool that lets you query the NYC Uber/Taxi dataset 
using natural language, powered by the Claude API and tool use.

## What it does
Ask questions in plain English about taxi trips and Claude will 
query the dataset and return a natural language answer.

## Tech Stack
- Python
- Claude API (Anthropic)
- Tool Use / Function Calling
- Pandas

## How to Run

1. Clone the repo
2. Install dependencies:
   pip install anthropic pandas python-dotenv
3. Add your Anthropic API key to a .env file:
   ANTHROPIC_API_KEY=your-key-here
4. Run:
   python3 nl_query.py

## Example
Ask a question about the NYC taxi dataset: Show me trips 
around latitude 40.769