"""
Script pour charger des données de test
"""

from database.connection import get_connection
from services.employee_service import EmployeeService
from services.skill_service import SkillService
from services.project_service import ProjectService
from models.employee import Employee
from models.skill import Skill
from models.project import Project



def load_test_data():
    """Charger des données de test réalistes"""

    conn = get_connection()
    emp_service = EmployeeService(conn)
    skill_service = SkillService(conn)
    proj_service = ProjectService(conn)

    print("🚀 Chargement des données de test...\n")

    # 1. Créer les compétences
    print("📚 Création des compétences...")

    skills_data = [
        ("SK001", "Python", "Programming", "Intermediate", "Langage de programmation polyvalent"),
        ("SK002", "JavaScript", "Programming", "Intermediate", "Langage pour le web"),
        ("SK003", "Java", "Programming", "Intermediate", "Langage orienté objet"),
        ("SK004", "React", "Framework", "Intermediate", "Framework frontend"),
        ("SK005", "Django", "Framework", "Intermediate", "Framework Python web"),
        ("SK006", "Docker", "DevOps", "Intermediate", "Conteneurisation"),
        ("SK007", "Kubernetes", "DevOps", "Advanced", "Orchestration de conteneurs"),
        ("SK008", "Machine Learning", "AI", "Advanced", "Intelligence artificielle"),
        ("SK009", "Data Analysis", "Data", "Intermediate", "Analyse de données"),
        ("SK010", "Neo4j", "Database", "Intermediate", "Base de données graphe"),
        ("SK011", "PostgreSQL", "Database", "Intermediate", "Base de données relationnelle"),
        ("SK012", "Git", "Tools", "Beginner", "Contrôle de version"),
    ]

    for skill_data in skills_data:
        skill = Skill(*skill_data)
        skill_service.create_skill(skill)

    # 2. Créer les prérequis
    print("\n🔗 Création des prérequis...")
    skill_service.add_prerequisite("SK008", "SK001", "Mandatory")  # ML nécessite Python
    skill_service.add_prerequisite("SK008", "SK009", "Mandatory")  # ML nécessite Data Analysis
    skill_service.add_prerequisite("SK007", "SK006", "Mandatory")  # K8s nécessite Docker
    skill_service.add_prerequisite("SK005", "SK001", "Mandatory")  # Django nécessite Python

    # 3. Créer les employés
    print("\n👥 Création des employés...")

    employees_data = [
        ("EMP001", "Ahmed Benali", "ahmed.benali@ehei.ma", "Full Stack Developer", 3),
        ("EMP002", "Fatima Zahra Idrissi", "fatima.idrissi@ehei.ma", "Data Scientist", 4),
        ("EMP003", "Youssef Alami", "youssef.alami@ehei.ma", "DevOps Engineer", 5),
        ("EMP004", "Salma Amrani", "salma.amrani@ehei.ma", "Frontend Developer", 2),
        ("EMP005", "Omar Bouzid", "omar.bouzid@ehei.ma", "Backend Developer", 3),
        ("EMP006", "Nadia Benchekroun", "nadia.benchekroun@ehei.ma", "ML Engineer", 4),
    ]

    for emp_data in employees_data:
        employee = Employee(*emp_data)
        emp_service.create_employee(employee)

    # 4. Assigner des compétences aux employés
    print("\n🎯 Assignation des compétences...")

    # Ahmed - Full Stack
    emp_service.add_skill_to_employee("EMP001", "SK001", 4, 3)  # Python
    emp_service.add_skill_to_employee("EMP001", "SK002", 5, 4)  # JavaScript
    emp_service.add_skill_to_employee("EMP001", "SK004", 4, 3)  # React
    emp_service.add_skill_to_employee("EMP001", "SK005", 3, 2)  # Django
    emp_service.add_skill_to_employee("EMP001", "SK012", 5, 4)  # Git

    # Fatima - Data Scientist
    emp_service.add_skill_to_employee("EMP002", "SK001", 5, 5)  # Python
    emp_service.add_skill_to_employee("EMP002", "SK008", 4, 3)  # ML
    emp_service.add_skill_to_employee("EMP002", "SK009", 5, 4)  # Data Analysis
    emp_service.add_skill_to_employee("EMP002", "SK011", 4, 3)  # PostgreSQL

    # Youssef - DevOps
    emp_service.add_skill_to_employee("EMP003", "SK006", 5, 5)  # Docker
    emp_service.add_skill_to_employee("EMP003", "SK007", 4, 3)  # Kubernetes
    emp_service.add_skill_to_employee("EMP003", "SK001", 3, 2)  # Python
    emp_service.add_skill_to_employee("EMP003", "SK012", 5, 5)  # Git

    # Salma - Frontend
    emp_service.add_skill_to_employee("EMP004", "SK002", 5, 3)  # JavaScript
    emp_service.add_skill_to_employee("EMP004", "SK004", 5, 3)  # React
    emp_service.add_skill_to_employee("EMP004", "SK012", 4, 2)  # Git

    # Omar - Backend
    emp_service.add_skill_to_employee("EMP005", "SK001", 4, 3)  # Python
    emp_service.add_skill_to_employee("EMP005", "SK003", 5, 4)  # Java
    emp_service.add_skill_to_employee("EMP005", "SK005", 4, 3)  # Django
    emp_service.add_skill_to_employee("EMP005", "SK011", 5, 4)  # PostgreSQL
    emp_service.add_skill_to_employee("EMP005", "SK012", 4, 3)  # Git

    # Nadia - ML Engineer
    emp_service.add_skill_to_employee("EMP006", "SK001", 5, 4)  # Python
    emp_service.add_skill_to_employee("EMP006", "SK008", 5, 4)  # ML
    emp_service.add_skill_to_employee("EMP006", "SK009", 4, 3)  # Data Analysis
    emp_service.add_skill_to_employee("EMP006", "SK006", 3, 1)  # Docker

    # 5. Créer les projets
    print("\n📁 Création des projets...")

    projects_data = [
        ("PRJ001", "Application Mobile E-Commerce",
         "Développement d'une app mobile pour la vente en ligne", "In Progress"),
        ("PRJ002", "Système de Recommandation",
         "Algorithme ML pour recommander des produits", "Planning"),
        ("PRJ003", "Infrastructure Cloud",
         "Migration vers Kubernetes", "In Progress"),
    ]

    for proj_data in projects_data:
        project = Project(*proj_data)
        proj_service.create_project(project)

    # 6. Définir les compétences requises pour les projets
    print("\n🎯 Définition des compétences requises...")

    # PRJ001 - App Mobile
    proj_service.add_required_skill("PRJ001", "SK002", "Critical", 4)  # JavaScript
    proj_service.add_required_skill("PRJ001", "SK004", "Critical", 4)  # React
    proj_service.add_required_skill("PRJ001", "SK001", "High", 3)  # Python

    # PRJ002 - ML
    proj_service.add_required_skill("PRJ002", "SK001", "Critical", 4)  # Python
    proj_service.add_required_skill("PRJ002", "SK008", "Critical", 4)  # ML
    proj_service.add_required_skill("PRJ002", "SK009", "High", 3)  # Data Analysis

    # PRJ003 - Cloud
    proj_service.add_required_skill("PRJ003", "SK006", "Critical", 4)  # Docker
    proj_service.add_required_skill("PRJ003", "SK007", "Critical", 4)  # Kubernetes

    # 7. Assigner des employés aux projets
    print("\n👥 Assignation des employés aux projets...")

    proj_service.assign_employee("PRJ001", "EMP001", "Lead Developer")
    proj_service.assign_employee("PRJ001", "EMP004", "Frontend Developer")

    proj_service.assign_employee("PRJ002", "EMP002", "Lead Data Scientist")
    proj_service.assign_employee("PRJ002", "EMP006", "ML Engineer")

    proj_service.assign_employee("PRJ003", "EMP003", "DevOps Lead")

    print("\n✅ Données de test chargées avec succès !")
    print("\n📊 Résumé:")
    print("   • 12 compétences créées")
    print("   • 6 employés créés")
    print("   • 3 projets créés")
    print("   • Relations HAS_SKILL et WORKS_ON créées")
    print("   • Prérequis de compétences définis")


if __name__ == "__main__":
    load_test_data()