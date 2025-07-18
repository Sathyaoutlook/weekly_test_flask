from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

movie_data = {
    'action': ['Mad Max: Fury Road', 'John Wick', 'Die Hard'],
    'comedy': ['Superbad', 'Step Brothers', 'The Mask'],
    'drama': ['The Shawshank Redemption', 'Forrest Gump', 'The Pursuit of Happyness'],
    'horror': ['Get Out', 'The Conjuring', 'A Quiet Place']
}

@app.route('/', methods=['GET', 'POST'])
def index():
    genres = list(movie_data.keys())
    if request.method == 'POST':
        selected_genre = request.form.get('genre')
        return redirect(url_for('movies', genre=selected_genre))
    return render_template('form.html', genres=genres)

@app.route('/movies/<genre>')
def movies(genre):
    genre = genre.lower()
    movies = movie_data.get(genre, [])
    return render_template('movies.html', genre=genre.capitalize(), movies=movies)

if __name__ == '__main__':
    app.run(debug=True)
