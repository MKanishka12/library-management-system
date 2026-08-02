from  flask import Flask,render_template,request,redirect
import sqlite3

# Create database and table

def create_database():

    conn=sqlite3.connect("library.db")

    cursor=conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book TEXT,
    author TEXT,
    price INTEGER )""")


    conn.commit()
    conn.close()

app=Flask(__name__)

# Home Page

@app.route('/')
def home():

    name = "kanishka "

    return render_template('index.html', name=name)

# Add New Book


@app.route("/add-book",methods=["GET","POST"])
def add_book():

    if request.method == "POST":

        book=request.form["book"]
        author=request.form["author"]
        price=request.form["price"]



        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO books (book, author, price) VALUES (?, ?, ?)",
            (book, author, price)
       )  

        conn.commit()
        conn.close()
        return redirect("/view-books") 

    return render_template("add_book.html")

@app.route("/view-books")
def view_books():

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    conn.close()

    return render_template(
    "view_books.html",
    books=books
)


@app.route("/delete-book/<int:id>")
def delete_book(id):

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM books WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/view-books")

@app.route("/edit-book/<int:id>", methods=["GET", "POST"])
def edit_book(id):

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    if request.method == "POST":

        book = request.form["book"]
        author = request.form["author"]
        price = request.form["price"]

        cursor.execute(
            "UPDATE books SET book=?, author=?, price=? WHERE id=?",
            (book, author, price, id)
        )

        conn.commit()
        conn.close()

        return redirect("/view-books")

    cursor.execute("SELECT * FROM books WHERE id=?", (id,))
    book = cursor.fetchone()

    conn.close()

    return render_template("edit_book.html", book=book)


if __name__ == '__main__':
    create_database()
    app.run(debug=True)