from flask import Flask, render_template, request
from transformers import pipeline

app = Flask(__name__)

sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model="blanchefort/rubert-base-cased-sentiment",
)


@app.route('/', methods=['GET'])
def index():
    return render_template("index.html")


@app.route('/', methods=['POST'])
def predict():
    CRINGE = ""
    user_text = request.form.get('message', "XXXXXX")
    lox = sentiment_analyzer(user_text)[0]

    label = lox["label"]
    if label == "POSITIVE":
        moodlolidkxdlolik = "оч веселый ты"
    if label == "NEGATIVE":
        moodlolidkxdlolik = "оч грустный ты"
    if label == "NEUTRAL":
        moodlolidkxdlolik = "нейтраль"

    CRINGE = generate_recommendation(moodlolidkxdlolik)

    return render_template("index.html", recomendation = CRINGE)


@app.route('/submit', methods = ['POST'])
def submit():
    user_message = request.form.get('message')

    # Простая логика ответа (можно расширить)
    if not user_message or user_message.strip() == "":
        lox = "Пожалуйста, напиши свое сообщение!"
    else:
        lox = "Все работает отлично! Жди обновы с новыми функциями! 🚀"

    return render_template("result.html", message = user_message, reply = lox)


if __name__ == '__main__':
    app.run(debug = True)
