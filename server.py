from flask import Flask, request, jsonify
import openai  # Заменим на API ChatGPT

app = Flask(__name__)

# Настройка API-ключа (если используешь OpenAI)
openai.api_key = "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"

@app.route("/alice", methods=["POST"])
def alice_skill():
    data = request.json
    user_text = data["request"]["original_utterance"]  # Получаем текст от пользователя

    # Отправляем запрос в ChatGPT
    try:
        response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": user_text}]
    )
    gpt_response = response["choices"][0]["message"]["content"]
except Exception as e:
    print("Ошибка OpenAI:", str(e))
    gpt_response = "Ошибка при обработке запроса."

return jsonify({
    "version": data["version"],
    "session": data["session"],
    "response": {
        "text": gpt_response,
        "end_session": False
    }
})
    # Получаем ответ и отправляем Алисе
    gpt_response = response["choices"][0]["message"]["content"]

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
