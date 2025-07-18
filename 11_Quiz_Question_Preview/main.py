from flask import Flask, render_template

app = Flask(__name__)

# Simulated quiz questions
questions = {
    '1': {
        'question': 'What is the capital of France?',
        'options': ['Paris', 'London', 'Berlin', 'Madrid']
    },
    '2': {
        'question': 'Which planet is known as the Red Planet?',
        'options': ['Earth', 'Mars', 'Jupiter', 'Venus']
    },
    '3': {
        'question': 'Who wrote "Hamlet"?',
        'options': ['Shakespeare', 'Charles Dickens', 'Mark Twain', 'Jane Austen']
    }
}

@app.route('/quiz/<question_id>')
def quiz(question_id):
    question = questions.get(question_id)
    if not question:
        return render_template('not_found.html', qid=question_id)
    return render_template('question.html', qid=question_id, question=question)

if __name__ == '__main__':
    app.run(debug=True)
