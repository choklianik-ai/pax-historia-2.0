from flask import render_template, request, redirect, url_for, session
from models.project import Project
from models.country import Country
from routes import project_bp

@project_bp.route('/create', methods=['GET', 'POST'])
def create_project():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        theme = request.form.get('theme')
        country_id = request.form.get('country_id')
        
        Project.create_project(session['user_id'], title, description, theme, country_id if country_id else None)
        return redirect(url_for('project.list_projects'))
    
    countries = Country.get_countries_by_user(session['user_id'])
    return render_template('create_project.html', countries=countries)

@project_bp.route('/list')
def list_projects():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    projects = Project.get_projects_by_user(session['user_id'])
    return render_template('projects_list.html', projects=projects)