from flask import render_template, request, redirect, url_for, session
from models.user import User
from routes import auth_bp

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        user_id = User.create_user(username, email, password)
        if user_id:
            session['user_id'] = user_id
            return redirect(url_for('index'))
        else:
            return 'Пользователь уже существует', 400
    
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.get_user_by_email(email)
        if user and User.check_password(user, password):
            session['user_id'] = str(user['_id'])
            return redirect(url_for('index'))
        else:
            return 'Неверный email или пароль', 401
    
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))