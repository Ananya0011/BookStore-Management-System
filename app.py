from flask import Flask, render_template, request, redirect, url_for
from database import get_db, close_db

app = Flask(__name__)


@app.route('/')
def index():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM books")
    books = cur.fetchall()
    close_db()
    return render_template('index.html', books=books)


@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        
        title = request.form['title']
        author = request.form['author']
        price = request.form['price']
        published_date = request.form['published_date']

        
        db = get_db()
        cur = db.cursor()
        cur.execute("INSERT INTO books (title, author, price, published_date) VALUES (%s, %s, %s, %s)", 
                    (title, author, price, published_date))
        db.commit()
        close_db()

        
        return redirect(url_for('index'))

    
    return render_template('add_book.html')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_book(id):
    db = get_db()
    cur = db.cursor()

    if request.method == 'POST':
        
        title = request.form['title']
        author = request.form['author']
        price = request.form['price']
        published_date = request.form['published_date']

        
        cur.execute("UPDATE books SET title = %s, author = %s, price = %s, published_date = %s WHERE id = %s", 
                    (title, author, price, published_date, id))
        db.commit()
        close_db()

        
        return redirect(url_for('index'))

    
    cur.execute("SELECT * FROM books WHERE id = %s", (id,))
    book = cur.fetchone()
    close_db()


    return render_template('edit_book.html', book=book)


@app.route('/delete/<int:id>')
def delete_book(id):
    db = get_db()
    cur = db.cursor()

    
    cur.execute("DELETE FROM books WHERE id = %s", (id,))
    db.commit()
    close_db()

    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)