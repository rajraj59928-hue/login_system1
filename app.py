from flask import Flask, render_template, request, redirect, session
from repository.auth_repository import get_user_by_email
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = "secret_key"

@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        user = get_user_by_email(email)
        if not user or not check_password_hash(user['password'], password):
            error = "Invalid email or password"
        else:
            session['user'] = email
            return redirect('/dashboard')

    return render_template('login.html', error=error)

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

if __name__ == '__main__':
    app.run(debug=True)
