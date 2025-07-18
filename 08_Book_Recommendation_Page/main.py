from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample book recommendations by genre
book_data = {
    'fantasy': ['Harry Potter', 'The Hobbit', 'Percy Jackson'],
    'sci-fi': ['Dune', 'Neuromancer', 'Ender\'s Game'],
    'mystery': ['Gone Girl', 'Sherlock Holmes', 'The Girl with the Dragon Tattoo'],
    'romance': ['Pride and Prejudice', 'The Notebook', 'Me Before You']
}

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        genre = request.form['genre'].lower()
        return redirect(url_for('show_books', genre=genre))
    return render_template('home.html')

@app.route('/books/<genre>')
def show_books(genre):
    books = book_data.get(genre, [])
    return render_template('books.html', genre=genre.capitalize(), books=books)

if __name__ == '__main__':
    app.run(debug=True)
