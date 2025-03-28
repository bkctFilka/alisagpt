import openai
import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# API-ключ OpenAI (должен быть в переменных окружения)
openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route("/alice", methods=["POST"])
def alice_skill():
    data = request.json

    if not data or "request" not in data or "original_utterance" not in data["request"]:
        return jsonify({"error": "Некорректный запрос"}), 400

    user_text = data["request"]["original_utterance"]

    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": user_text}]
        )
        gpt_response = response.choices[0].message.content
    except Exception as e:
        print("Ошибка OpenAI:", str(e))
        gpt_response = f"Ошибка: {str(e)}"

    return jsonify({
        "version": data["version"],
        "session": data["session"],
        "response": {
            "text": gpt_response,
            "end_session": False
        }
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
