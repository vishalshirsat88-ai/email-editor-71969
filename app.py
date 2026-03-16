

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_bcrypt import Bcrypt
from db import db
from models import User

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key_here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///email_editor.db'
bcrypt = Bcrypt(app)

@app.route('/')
def index():
    """Landing page for Email Editor"""
    return render_template('index.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    """Signup endpoint for users"""
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password == confirm_password:
            new_user = User(username=username, email=email, password=bcrypt.generate_password_hash(password).decode('utf-8'))
            db.session.add(new_user)
            db.session.commit()
            flash('User created successfully!')
            return redirect(url_for('login'))
        else:
            flash('Passwords do not match!')
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login endpoint for users"""
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        user = User.query.filter_by(email=email).first()
        if user and bcrypt.check_password_hash(user.password, password):
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password!')
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    """Dashboard route for authenticated users"""
    return render_template('dashboard.html')

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

