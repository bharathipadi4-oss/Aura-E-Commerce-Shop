from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "bharathi123"
def create_profile_table():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS profile (
        id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT,
        phone TEXT,
        address TEXT
    )
    """)

    cursor.execute("SELECT * FROM profile WHERE id=1")
    data = cursor.fetchone()

    if data is None:
        cursor.execute("""
        INSERT INTO profile
        (id, name, email, phone, address)
        VALUES
        (1,
        'Bharathi Devi',
        'bharathipadi4@gmail.com',
        '1234567890',
        'Hyderabad, India')
        """)

    conn.commit()
    conn.close()


create_profile_table()

@app.route('/')
def home():
    return render_template('index.html')



@app.route('/products')
def products():
    return render_template('products.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(username, email, password) VALUES (?, ?, ?)",
            (username, email, password)
        )

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('register.html')

@app.route('/checkout')
def checkout():
    return render_template("checkout.html")

@app.route('/profile')
def profile():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM profile WHERE id=1")

    user = cursor.fetchone()

    conn.close()

    return render_template("profile.html", user=user)


@app.route('/assistant')
def assistant():
    return render_template("assistant.html")

@app.route('/edit_profile', methods=['GET','POST'])
def edit_profile():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    if request.method == "POST":

        name=request.form["name"]
        email=request.form["email"]
        phone=request.form["phone"]
        address=request.form["address"]

        cursor.execute("""
        UPDATE profile
        SET
        name=?,
        email=?,
        phone=?,
        address=?
        WHERE id=1
        """,(name,email,phone,address))

        conn.commit()
        conn.close()

        return redirect("/profile")

    cursor.execute("SELECT * FROM profile WHERE id=1")

    user=cursor.fetchone()

    conn.close()

    return render_template("edit_profile.html",user=user)



@app.route('/place_order', methods=['POST'])
def place_order():
    return """
    <script>
        alert("Order Placed Successfully!");
        window.location.href="/";
    </script>
    """


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            return redirect('/')

    return render_template('login.html')



if __name__ == '__main__':
    app.run(debug=True)