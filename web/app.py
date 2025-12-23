"""
Application Flask - Interface web pour Skills Management
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from database.connection import get_connection
from services.employee_service import EmployeeService
from services.skill_service import SkillService
from services.project_service import ProjectService

app = Flask(__name__,
            template_folder='../templates',
            static_folder='../static')
CORS(app)

# Initialiser les services
conn = get_connection()
employee_service = EmployeeService(conn)
skill_service = SkillService(conn)
project_service = ProjectService(conn)


@app.route('/')
def index():
    """Page d'accueil"""
    return render_template('index.html')


# ========== API ENDPOINTS ==========

# ----- Employés -----
@app.route('/api/employees', methods=['GET'])
def get_employees():
    """Récupérer tous les employés"""
    try:
        employees = employee_service.list_all_employees()
        return jsonify([{
            'id': emp.id,
            'name': emp.name,
            'email': emp.email,
            'position': emp.position,
            'experience_years': emp.experience_years
        } for emp in employees])
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/employees/<employee_id>', methods=['GET'])
def get_employee(employee_id):
    """Récupérer un employé par ID"""
    try:
        employee = employee_service.get_employee(employee_id)
        if employee:
            skills = employee_service.get_employee_skills(employee_id)
            return jsonify({
                'id': employee.id,
                'name': employee.name,
                'email': employee.email,
                'position': employee.position,
                'experience_years': employee.experience_years,
                'skills': skills
            })
        return jsonify({'error': 'Employé non trouvé'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/employees', methods=['POST'])
def create_employee():
    """Créer un nouvel employé"""
    try:
        data = request.json
        from models.employee import Employee

        employee = Employee(
            id=data['id'],
            name=data['name'],
            email=data['email'],
            position=data['position'],
            experience_years=data.get('experience_years', 0)
        )

        result = employee_service.create_employee(employee)
        if result:
            return jsonify({'message': 'Employé créé', 'id': result.id}), 201
        return jsonify({'error': 'Échec de création'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/employees/<employee_id>', methods=['DELETE'])
def delete_employee(employee_id):
    """Supprimer un employé"""
    try:
        employee_service.delete_employee(employee_id)
        return jsonify({'message': 'Employé supprimé'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ----- Compétences -----
@app.route('/api/skills', methods=['GET'])
def get_skills():
    """Récupérer toutes les compétences"""
    try:
        skills = skill_service.list_all_skills()
        return jsonify([{
            'id': skill.id,
            'name': skill.name,
            'category': skill.category,
            'difficulty_level': skill.difficulty_level,
            'description': skill.description
        } for skill in skills])
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/skills', methods=['POST'])
def create_skill():
    """Créer une nouvelle compétence"""
    try:
        data = request.json
        from models.skill import Skill

        skill = Skill(
            id=data['id'],
            name=data['name'],
            category=data['category'],
            difficulty_level=data.get('difficulty_level', 'Intermediate'),
            description=data.get('description', '')
        )

        result = skill_service.create_skill(skill)
        if result:
            return jsonify({'message': 'Compétence créée', 'id': result.id}), 201
        return jsonify({'error': 'Échec de création'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ----- Projets -----
@app.route('/api/projects', methods=['GET'])
def get_projects():
    """Récupérer tous les projets"""
    try:
        projects = project_service.list_all_projects()
        return jsonify([{
            'id': proj.id,
            'name': proj.name,
            'description': proj.description,
            'status': proj.status,
            'start_date': proj.start_date
        } for proj in projects])
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/projects/<project_id>/team', methods=['GET'])
def get_project_team(project_id):
    """Récupérer l'équipe d'un projet"""
    try:
        team = project_service.get_project_team(project_id)
        return jsonify(team)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/projects/<project_id>/qualified', methods=['GET'])
def get_qualified_employees(project_id):
    """Trouver les employés qualifiés pour un projet"""
    try:
        candidates = project_service.find_qualified_employees(project_id)
        return jsonify(candidates)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ----- Requêtes avancées -----
@app.route('/api/skills/<skill_name>/learning-path', methods=['GET'])
def get_learning_path(skill_name):
    """Obtenir le chemin d'apprentissage"""
    try:
        path = skill_service.get_learning_path(skill_name)
        return jsonify({'skill': skill_name, 'path': path})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Obtenir les statistiques globales"""
    try:
        query = """
        MATCH (e:Employee) WITH COUNT(e) AS emp_count
        MATCH (s:Skill) WITH emp_count, COUNT(s) AS skill_count
        MATCH (p:Project) WITH emp_count, skill_count, COUNT(p) AS proj_count
        MATCH (:Employee)-[r:HAS_SKILL]->(:Skill)
        RETURN emp_count, skill_count, proj_count, COUNT(r) AS relations_count
        """
        result = conn.execute_query(query)
        return jsonify(result[0] if result else {})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("🚀 Démarrage du serveur web...")
    print("📍 URL: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)