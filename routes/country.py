from flask import render_template, request, redirect, url_for, session
from models.country import Country
from routes import country_bp

@country_bp.route('/create', methods=['GET', 'POST'])
def create_country():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        regions = request.form.getlist('regions')
        
        Country.create_country(session['user_id'], name, description, regions)
        return redirect(url_for('country.list_countries'))
    
    return render_template('create_country.html')

@country_bp.route('/list')
def list_countries():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    countries = Country.get_countries_by_user(session['user_id'])
    return render_template('regions.html', countries=countries)

@country_bp.route('/<country_id>')
def view_country(country_id):
    country = Country.get_country_by_id(country_id)
    if not country:
        return 'Страна не найдена', 404
    
    return render_template('dashboard.html', country=country)