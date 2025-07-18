from flask import Flask, render_template

app = Flask(__name__)

news_data = {
    "sports": [
        "India wins the cricket world cup!",
        "Olympics 2025: Preparations in full swing.",
        "Top 10 football goals of the year."
    ],
    "tech": [
        "OpenAI releases new AI model.",
        "Quantum computing breakthrough achieved.",
        "Tech startups raise record funding this quarter."
    ],
    "health": [
        "New vaccine shows 95% effectiveness.",
        "Tips for a healthier lifestyle in 2025.",
        "Mental health awareness is on the rise."
    ]
}

@app.route('/news/<category>')
def news_category(category):
    articles = news_data.get(category.lower(), [])
    return render_template('news.html', category=category.title(), articles=articles)

if __name__ == '__main__':
    app.run(debug=True)
