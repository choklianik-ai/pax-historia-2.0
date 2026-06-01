from flask import Flask, render_template, session
from config import Config
from routes.auth import auth_bp
from routes.country import country_bp
from routes.project import project_bp

app = Flask(__name__)
app.config.from_object(Config)

# Регистрация blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(country_bp, url_prefix='/country')
app.register_blueprint(project_bp, url_prefix='/project')

@app.route('/')
def index():
    if 'user_id' in session:
        return render_template('dashboard.html')
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)