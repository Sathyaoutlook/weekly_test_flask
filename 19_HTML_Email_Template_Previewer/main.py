from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def preview():
    if request.method == 'POST':
        title = request.form.get('title')
        body = request.form.get('body')
        return render_template('preview.html', title=title, body=body)
    return render_template('form.html')

if __name__ == '__main__':
    app.run(debug=True)
