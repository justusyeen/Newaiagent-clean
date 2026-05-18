from flask import Flask, request, jsonify, render_template
from openai import OpenAI

app = Flask(__name__)

import os

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ.get("OPENROUTER_API_KEY")
)

messages = [
    {"role": "system", "content": "You are a helpful AI assistant."}
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="deepseek/deepseek-chat",
        messages=messages
    )

    reply = response.choices[0].message.content

    messages.append({"role": "assistant", "content": reply})

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)