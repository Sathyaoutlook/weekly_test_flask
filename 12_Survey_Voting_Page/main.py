from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/survey', methods=['GET', 'POST'])
def survey():
    if request.method == 'POST':
        choice = request.form.get('language')
        return redirect(url_for('thank_you', vote=choice))
    return render_template('survey.html')

@app.route('/thank-you')
def thank_you():
    vote = request.args.get('vote')
    return render_template('thank_you.html', vote=vote)

if __name__ == '__main__':
    app.run(debug=True)
