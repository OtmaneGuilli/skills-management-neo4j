"""
Interface CLI - Menu interactif pour l'application
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from database.connection import get_connection
from services.employee_service import EmployeeService
from services.skill_service import SkillService
from services.project_service import ProjectService
from models.employee import Employee
from models.skill import Skill
from models.project import Project

console = Console()


class CLI:
    """Interface en ligne de commande"""

    def __init__(self):
        self.conn = get_connection()
        self.employee_service = EmployeeService(self.conn)
        self.skill_service = SkillService(self.conn)
        self.project_service = ProjectService(self.conn)

    def display_menu(self):
        """Afficher le menu principal"""
        console.clear()
        console.print(Panel.fit(
            "[bold cyan]🎯 Skills Management System[/bold cyan]\n"
            "[dim]Système de gestion de compétences avec Neo4j[/dim]",
            border_style="cyan"
        ))

        console.print("\n[bold yellow]📋 GESTION DES DONNÉES[/bold yellow]")
        console.print("  1. Gérer les Employés")
        console.print("  2. Gérer les Compétences")
        console.print("  3. Gérer les Projets")

        console.print("\n[bold green]🔍 REQUÊTES AVANCÉES[/bold green]")
        console.print("  4. Trouver des employés qualifiés pour un projet")
        console.print("  5. Afficher le chemin d'apprentissage d'une compétence")
        console.print("  6. Afficher les statistiques globales")

        console.print("\n[bold red]🗑️  UTILITAIRES[/bold red]")
        console.print("  7. Vider la base de données")
        console.print("  0. Quitter")

        console.print("\n" + "─" * 50)

    def employee_menu(self):
        """Menu de gestion des employés"""
        while True:
            console.clear()
            console.print(Panel("[bold]👥 Gestion des Employés[/bold]", style="cyan"))
            console.print("\n1. Créer un employé")
            console.print("2. Lister tous les employés")
            console.print("3. Voir les détails d'un employé")
            console.print("4. Ajouter une compétence à un employé")
            console.print("5. Modifier un employé")
            console.print("6. Supprimer un employé")
            console.print("0. Retour")

            choice = input("\n➤ Votre choix : ")

            if choice == "1":
                self.create_employee()
            elif choice == "2":
                self.list_employees()
            elif choice == "3":
                self.view_employee_details()
            elif choice == "4":
                self.add_skill_to_employee()
            elif choice == "5":
                self.update_employee()
            elif choice == "6":
                self.delete_employee()
            elif choice == "0":
                break

    def create_employee(self):
        """Créer un nouvel employé"""
        console.print("\n[bold]➕ Créer un nouvel employé[/bold]")

        emp_id = input("ID de l'employé (ex: EMP001) : ")
        name = input("Nom complet : ")
        email = input("Email : ")
        position = input("Poste : ")
        experience = int(input("Années d'expérience : ") or 0)

        employee = Employee(emp_id, name, email, position, experience)
        self.employee_service.create_employee(employee)

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def list_employees(self):
        """Lister tous les employés"""
        console.print("\n[bold]📋 Liste des employés[/bold]\n")

        employees = self.employee_service.list_all_employees()

        if not employees:
            console.print("[yellow]Aucun employé trouvé.[/yellow]")
        else:
            table = Table(show_header=True, header_style="bold cyan")
            table.add_column("ID", style="dim")
            table.add_column("Nom")
            table.add_column("Poste")
            table.add_column("Email")
            table.add_column("Expérience", justify="right")

            for emp in employees:
                table.add_row(
                    emp.id,
                    emp.name,
                    emp.position,
                    emp.email,
                    f"{emp.experience_years} ans"
                )

            console.print(table)

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def view_employee_details(self):
        """Voir les détails d'un employé"""
        emp_id = input("\nID de l'employé : ")

        employee = self.employee_service.get_employee(emp_id)

        if employee:
            console.print(f"\n[bold cyan]👤 {employee.name}[/bold cyan]")
            console.print(f"   Poste: {employee.position}")
            console.print(f"   Email: {employee.email}")
            console.print(f"   Expérience: {employee.experience_years} ans")

            # Compétences
            skills = self.employee_service.get_employee_skills(emp_id)

            if skills:
                console.print("\n[bold]🎯 Compétences:[/bold]")
                for skill in skills:
                    console.print(f"   • {skill['skill']} - Niveau {skill['level']}/5 ({skill['years']} ans)")
            else:
                console.print("\n[dim]Aucune compétence enregistrée[/dim]")
        else:
            console.print("[red]❌ Employé non trouvé[/red]")

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def add_skill_to_employee(self):
        """Ajouter une compétence à un employé"""
        console.print("\n[bold]➕ Ajouter une compétence[/bold]")

        emp_id = input("ID de l'employé : ")
        skill_id = input("ID de la compétence : ")
        level = int(input("Niveau de maîtrise (1-5) : "))
        years = int(input("Années d'expérience : "))

        self.employee_service.add_skill_to_employee(emp_id, skill_id, level, years)

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def update_employee(self):
        """Modifier un employé"""
        emp_id = input("\nID de l'employé à modifier : ")

        console.print("\n[dim]Laissez vide pour ne pas modifier[/dim]")
        name = input("Nouveau nom : ")
        position = input("Nouveau poste : ")
        email = input("Nouvel email : ")

        updates = {}
        if name:
            updates['name'] = name
        if position:
            updates['position'] = position
        if email:
            updates['email'] = email

        if updates:
            self.employee_service.update_employee(emp_id, **updates)
        else:
            console.print("[yellow]Aucune modification[/yellow]")

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def delete_employee(self):
        """Supprimer un employé"""
        emp_id = input("\nID de l'employé à supprimer : ")

        confirm = input(f"⚠️  Confirmer la suppression de {emp_id} ? (oui/non) : ")

        if confirm.lower() in ['oui', 'o', 'yes', 'y']:
            self.employee_service.delete_employee(emp_id)
        else:
            console.print("[yellow]Suppression annulée[/yellow]")

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def skill_menu(self):
        """Menu de gestion des compétences"""
        while True:
            console.clear()
            console.print(Panel("[bold]🎯 Gestion des Compétences[/bold]", style="green"))
            console.print("\n1. Créer une compétence")
            console.print("2. Lister toutes les compétences")
            console.print("3. Ajouter un prérequis")
            console.print("4. Supprimer une compétence")
            console.print("0. Retour")

            choice = input("\n➤ Votre choix : ")

            if choice == "1":
                self.create_skill()
            elif choice == "2":
                self.list_skills()
            elif choice == "3":
                self.add_prerequisite()
            elif choice == "4":
                self.delete_skill()
            elif choice == "0":
                break

    def create_skill(self):
        """Créer une nouvelle compétence"""
        console.print("\n[bold]➕ Créer une nouvelle compétence[/bold]")

        skill_id = input("ID de la compétence (ex: SK001) : ")
        name = input("Nom de la compétence : ")
        category = input("Catégorie (ex: Programming, DevOps, AI) : ")
        difficulty = input("Niveau de difficulté (Beginner/Intermediate/Advanced) : ") or "Intermediate"
        description = input("Description : ")

        skill = Skill(skill_id, name, category, difficulty, description)
        self.skill_service.create_skill(skill)

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def list_skills(self):
        """Lister toutes les compétences"""
        console.print("\n[bold]📋 Liste des compétences[/bold]\n")

        skills = self.skill_service.list_all_skills()

        if not skills:
            console.print("[yellow]Aucune compétence trouvée.[/yellow]")
        else:
            table = Table(show_header=True, header_style="bold green")
            table.add_column("ID", style="dim")
            table.add_column("Nom")
            table.add_column("Catégorie")
            table.add_column("Difficulté")

            for skill in skills:
                table.add_row(
                    skill.id,
                    skill.name,
                    skill.category,
                    skill.difficulty_level
                )

            console.print(table)

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def add_prerequisite(self):
        """Ajouter un prérequis"""
        console.print("\n[bold]🔗 Ajouter un prérequis[/bold]")

        skill_id = input("ID de la compétence cible : ")
        prereq_id = input("ID de la compétence prérequise : ")
        type_prereq = input("Type (Mandatory/Recommended) : ") or "Mandatory"

        self.skill_service.add_prerequisite(skill_id, prereq_id, type_prereq)

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def delete_skill(self):
        """Supprimer une compétence"""
        skill_id = input("\nID de la compétence à supprimer : ")

        confirm = input(f"⚠️  Confirmer la suppression de {skill_id} ? (oui/non) : ")

        if confirm.lower() in ['oui', 'o', 'yes', 'y']:
            self.skill_service.delete_skill(skill_id)
        else:
            console.print("[yellow]Suppression annulée[/yellow]")

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def project_menu(self):
        """Menu de gestion des projets"""
        while True:
            console.clear()
            console.print(Panel("[bold]📁 Gestion des Projets[/bold]", style="magenta"))
            console.print("\n1. Créer un projet")
            console.print("2. Lister tous les projets")
            console.print("3. Ajouter une compétence requise")
            console.print("4. Assigner un employé")
            console.print("5. Voir l'équipe d'un projet")
            console.print("6. Supprimer un projet")
            console.print("0. Retour")

            choice = input("\n➤ Votre choix : ")

            if choice == "1":
                self.create_project()
            elif choice == "2":
                self.list_projects()
            elif choice == "3":
                self.add_required_skill()
            elif choice == "4":
                self.assign_employee()
            elif choice == "5":
                self.view_project_team()
            elif choice == "6":
                self.delete_project()
            elif choice == "0":
                break

    def create_project(self):
        """Créer un nouveau projet"""
        console.print("\n[bold]➕ Créer un nouveau projet[/bold]")

        proj_id = input("ID du projet (ex: PRJ001) : ")
        name = input("Nom du projet : ")
        description = input("Description : ")
        status = input("Status (Planning/In Progress/Completed) : ") or "Planning"

        project = Project(proj_id, name, description, status)
        self.project_service.create_project(project)

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def list_projects(self):
        """Lister tous les projets"""
        console.print("\n[bold]📋 Liste des projets[/bold]\n")

        projects = self.project_service.list_all_projects()

        if not projects:
            console.print("[yellow]Aucun projet trouvé.[/yellow]")
        else:
            table = Table(show_header=True, header_style="bold magenta")
            table.add_column("ID", style="dim")
            table.add_column("Nom")
            table.add_column("Status")
            table.add_column("Date de début")

            for proj in projects:
                table.add_row(
                    proj.id,
                    proj.name,
                    proj.status,
                    proj.start_date
                )

            console.print(table)

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def add_required_skill(self):
        """Ajouter une compétence requise"""
        console.print("\n[bold]➕ Ajouter une compétence requise[/bold]")

        proj_id = input("ID du projet : ")
        skill_id = input("ID de la compétence : ")
        importance = input("Importance (Critical/High/Medium/Low) : ") or "High"
        min_level = int(input("Niveau minimum (1-5) : ") or 3)

        self.project_service.add_required_skill(proj_id, skill_id, importance, min_level)

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def assign_employee(self):
        """Assigner un employé à un projet"""
        console.print("\n[bold]➕ Assigner un employé[/bold]")

        proj_id = input("ID du projet : ")
        emp_id = input("ID de l'employé : ")
        role = input("Rôle (ex: Lead Developer, Tester) : ") or "Developer"

        self.project_service.assign_employee(proj_id, emp_id, role)

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def view_project_team(self):
        """Voir l'équipe d'un projet"""
        proj_id = input("\nID du projet : ")

        team = self.project_service.get_project_team(proj_id)

        if team:
            console.print(f"\n[bold cyan]👥 Équipe du projet {proj_id}[/bold cyan]\n")

            table = Table(show_header=True, header_style="bold cyan")
            table.add_column("Nom")
            table.add_column("Poste")
            table.add_column("Rôle dans le projet")

            for member in team:
                table.add_row(
                    member['name'],
                    member['position'],
                    member['role']
                )

            console.print(table)
        else:
            console.print("[yellow]Aucun membre assigné à ce projet[/yellow]")

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def delete_project(self):
        """Supprimer un projet"""
        proj_id = input("\nID du projet à supprimer : ")

        confirm = input(f"⚠️  Confirmer la suppression de {proj_id} ? (oui/non) : ")

        if confirm.lower() in ['oui', 'o', 'yes', 'y']:
            self.project_service.delete_project(proj_id)
        else:
            console.print("[yellow]Suppression annulée[/yellow]")

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def find_qualified_employees_for_project(self):
        """Trouver des employés qualifiés"""
        proj_id = input("\nID du projet : ")

        candidates = self.project_service.find_qualified_employees(proj_id)

        if candidates:
            console.print(f"\n[bold green]✅ Employés qualifiés pour {proj_id}[/bold green]\n")

            table = Table(show_header=True, header_style="bold green")
            table.add_column("ID")
            table.add_column("Nom")
            table.add_column("Poste")
            table.add_column("Compétences", justify="center")
            table.add_column("Niveau moyen", justify="right")

            for candidate in candidates:
                table.add_row(
                    candidate['employee_id'],
                    candidate['name'],
                    candidate['position'],
                    str(candidate['matched_skills']),
                    f"{candidate['average_proficiency']}/5"
                )

            console.print(table)
        else:
            console.print("[yellow]Aucun employé qualifié trouvé[/yellow]")

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def show_learning_path(self):
        """Afficher le chemin d'apprentissage"""
        skill_name = input("\nNom de la compétence : ")

        path = self.skill_service.get_learning_path(skill_name)

        if path:
            console.print(f"\n[bold cyan]📚 Chemin d'apprentissage pour {skill_name}[/bold cyan]\n")

            for i, skill in enumerate(path, 1):
                console.print(f"   {i}. {skill}")
        else:
            console.print(f"[yellow]Aucun prérequis pour {skill_name}[/yellow]")

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def show_statistics(self):
        """Afficher les statistiques"""
        query = """
        MATCH (e:Employee) WITH COUNT(e) AS emp_count
        MATCH (s:Skill) WITH emp_count, COUNT(s) AS skill_count
        MATCH (p:Project) WITH emp_count, skill_count, COUNT(p) AS proj_count
        MATCH (:Employee)-[r:HAS_SKILL]->(:Skill)
        RETURN emp_count, skill_count, proj_count, COUNT(r) AS relations_count
        """

        result = self.conn.execute_query(query)

        if result:
            stats = result[0]

            console.print("\n[bold cyan]📊 Statistiques globales[/bold cyan]\n")
            console.print(f"👥 Employés: {stats['emp_count']}")
            console.print(f"🎯 Compétences: {stats['skill_count']}")
            console.print(f"📁 Projets: {stats['proj_count']}")
            console.print(f"🔗 Relations HAS_SKILL: {stats['relations_count']}")

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def clear_database(self):
        """Vider la base de données"""
        console.print("\n[bold red]⚠️  ATTENTION : Cette action supprime TOUTES les données ![/bold red]")

        confirm = input("Taper 'SUPPRIMER' pour confirmer : ")

        if confirm == "SUPPRIMER":
            self.conn.clear_database()
            console.print("[green]✅ Base de données vidée[/green]")
        else:
            console.print("[yellow]Action annulée[/yellow]")

        input("\n✅ Appuyez sur Entrée pour continuer...")

    def run(self):
        """Lancer l'application"""
        while True:
            self.display_menu()
            choice = input("\n➤ Votre choix : ")

            if choice == "1":
                self.employee_menu()
            elif choice == "2":
                self.skill_menu()
            elif choice == "3":
                self.project_menu()
            elif choice == "4":
                self.find_qualified_employees_for_project()
            elif choice == "5":
                self.show_learning_path()
            elif choice == "6":
                self.show_statistics()
            elif choice == "7":
                self.clear_database()
            elif choice == "0":
                console.print("\n[bold cyan]👋 Au revoir ![/bold cyan]")
                break
            else:
                console.print("[red]❌ Choix invalide[/red]")
                input("\nAppuyez sur Entrée...")