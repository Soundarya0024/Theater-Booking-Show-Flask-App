from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "your_secret_key"

# MySQL configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Mysql@12345',
    'database': 'theater_booking'
}

# Helper function to connect
def get_db_connection():
    return mysql.connector.connect(**db_config)

# ---------------- MOVIES DATA ----------------
movies = {
    1: {
        "title": "The Greatest of All Time (GOAT)",
        "director": "Venkat Prabhu",
        "actors": "Vijay, Prashanth, Prabhu Deva",
        "music": "Yuvan Shankar Raja",
        "reviews": "An action-packed entertainer with Vijay's stylish performance.",
        "ratings": "⭐ 4.3/5",
        "cinematographer": "Kartik Kannan",
        "editor": "Praveen KL"
    },
    2: {
        "title": "Kanguva",
        "director": "Siva",
        "actors": "Suriya, Disha Patani",
        "music": "Devi Sri Prasad",
        "reviews": "A fantasy action drama with breathtaking visuals.",
        "ratings": "⭐ 4.5/5",
        "cinematographer": "Vettri",
        "editor": "Nanthesh"
    },
    # ... add rest here
}

# ---------------- AUTH ROUTES ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM users WHERE username=%s OR email=%s", (username, email))
        existing_user = cursor.fetchone()
        if existing_user:
            flash("⚠️ Username or Email already exists!", "error")
            conn.close()
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password)
        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
            (username, email, hashed_password)
        )
        conn.commit()
        conn.close()
        flash("✅ Registration successful! Please log in.", "success")
        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
        user = cursor.fetchone()
        conn.close()

        if not user:
            flash("⚠️ Account not found. Please register.", "error")
            return redirect(url_for('register'))

        if check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash("✅ Login successful!", "success")
            return redirect(url_for('home'))
        else:
            flash("❌ Wrong password!", "error")
            return redirect(url_for('login'))

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash("Logged out successfully!", "success")
    return redirect(url_for('login'))


# ---------------- MAIN APP ROUTES ----------------
@app.route('/')
def root():
    return redirect(url_for('login'))


@app.route('/home')
def home():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('home.html', username=session['username'], movies=movies)


@app.route('/movie/<int:movie_id>')
def movie_details(movie_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    # Get movie directly from dictionary
    movie = movies.get(movie_id)

    if not movie:
        return "Movie not found", 404

    return render_template('movie_details.html', movie=movie)

# Theater booking page (GET) + handle booking (POST)
@app.route('/booking/<int:movie_id>', methods=['GET', 'POST'])
def theater_booking_show(movie_id):
    if 'username' not in session:
        return redirect(url_for('login'))

    # Example movie details (replace with DB lookup)
    movie = {
        "id": movie_id,
        "title": "Sample Movie"
    }

    if request.method == 'POST':
        # Collect booking form data
        theater = request.form['theater']
        selected_movie = request.form['movie']
        seat_type = request.form['seat_type']
        seats = request.form['seats']
        show_time = request.form['show_time']

        # Save in session for confirmation page
        session['booking'] = {
            "theater": theater,
            "movie": selected_movie,
            "seat_type": seat_type,
            "seats": seats,
            "show_time": show_time
        }

        return redirect(url_for('confirmation'))

    # GET → show booking form
    return render_template('theater booking show.html',
                           username=session['username'],
                           movie=movie)


@app.route('/confirmation')
def confirmation():
    if 'username' not in session:
        return redirect(url_for('login'))

    booking = session.get('booking', None)
    if not booking:
        return redirect(url_for('home'))

    return render_template('confirmation.html',
                           username=session['username'],
                           booking=booking)

    

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)
