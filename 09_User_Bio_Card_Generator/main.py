from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def bio_card():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        hobbies = [h.strip() for h in request.form['hobbies'].split(',')]
        return render_template('card.html', name=name, age=age, hobbies=hobbies)
    return render_template('form.html')

if __name__ == '__main__':
    app.run(debug=True)
