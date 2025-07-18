from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/greet/<name>')
def greet(name):
    lang = request.args.get('lang', 'en')
    greetings = {
        'en': 'Hello',
        'es': 'Hola',
        'fr': 'Bonjour',
        'de': 'Hallo',
        'hi': 'Namaste'
    }
    greeting = greetings.get(lang, 'Hello')
    return render_template('greet.html', name=name, greeting=greeting)

if __name__ == '__main__':
    app.run(debug=True)
