import os
import requests
from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder="static", static_url_path="")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

SUMMARY_PROMPT = "Act as a careful summarization assistant. Condense the user's text into exactly 3 bullet points, each one a short, standalone sentence covering a different key idea — bullets should not repeat each other. Stay strictly within the source text: no added opinions, no outside facts, no intro line, no closing remark. Respond with only the 3 bullets, each one starting with '- '."

TAG_PROMPT = "You are a tagging assistant. Given a paragraph, return 3 to 6 short category tags that describe what it's about. Output only the tags separated by commas, no numbering, no explanations."


def call_groq(messages):
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }
    body = {
        "model": "llama-3.1-8b-instant",
        "messages": messages,
        "temperature": 0.3,
    }
    res = requests.post(GROQ_URL, headers=headers, json=body)
    if res.status_code != 200:
        return None, res.text
    return res.json()["choices"][0]["message"]["content"], None


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/summarize", methods=["POST"])
def summarize():
    data = request.get_json()
    txt = data.get("text", "").strip()

    if not txt:
        return jsonify({"error": "No text provided"}), 400
    if not GROQ_API_KEY:
        return jsonify({"error": "Missing GROQ_API_KEY"}), 500

    messages = [
        {"role": "system", "content": SUMMARY_PROMPT},
        {"role": "user", "content": txt},
    ]
    reply, err = call_groq(messages)
    if err:
        return jsonify({"error": "Groq API error", "detail": err}), 500

    bullets = [line.strip("-• ").strip() for line in reply.split("\n") if line.strip()]
    return jsonify({"bullets": bullets})


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    topic = data.get("topic", "").strip()
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "No question provided"}), 400
    if not GROQ_API_KEY:
        return jsonify({"error": "Missing GROQ_API_KEY"}), 500

    topic_label = topic if topic else "general knowledge"
    sys_prompt = (
        f"You answer questions about {topic_label}. Keep answers short, a few "
        f"sentences max. If the question is unrelated to {topic_label}, say you "
        f"can only help with that topic."
    )
    messages = [
        {"role": "system", "content": sys_prompt},
        {"role": "user", "content": question},
    ]
    reply, err = call_groq(messages)
    if err:
        return jsonify({"error": "Groq API error", "detail": err}), 500

    return jsonify({"answer": reply.strip()})


@app.route("/tags", methods=["POST"])
def tags():
    data = request.get_json()
    txt = data.get("text", "").strip()

    if not txt:
        return jsonify({"error": "No text provided"}), 400
    if not GROQ_API_KEY:
        return jsonify({"error": "Missing GROQ_API_KEY"}), 500

    messages = [
        {"role": "system", "content": TAG_PROMPT},
        {"role": "user", "content": txt},
    ]
    reply, err = call_groq(messages)
    if err:
        return jsonify({"error": "Groq API error", "detail": err}), 500

    tag_list = [t.strip() for t in reply.split(",") if t.strip()]
    return jsonify({"tags": tag_list})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
