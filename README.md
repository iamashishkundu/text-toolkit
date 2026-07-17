# Text Toolkit

A small Flask app with three tools, all powered by Groq's free
llama-3.1-8b-instant model.

- Text Summarizer: paste text, get back a 3 bullet summary
- Topic Q&A: set a topic, then ask it questions about that topic
- Smart Tagging: paste a paragraph, get back relevant category tags

## Setup

1. `pip install -r requirements.txt`
2. Create a `.env` file and set your Groq API key
3. Run `python app.py`
4. Open `http://localhost:5000` in your browser

## Video walkthrough

https://www.loom.com/share/1301dc9caa5c432cbcd678bbcde2989c

## Notes

Everything runs through one shared function that calls Groq's chat
completions endpoint. No database, no session storage each request is
independent.
