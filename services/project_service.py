"""
Service Project - Opérations CRUD pour les projets
"""

from models.project import Project


class ProjectService:
    """Service pour gérer les projets"""

    def __init__(self, connection):
        self.conn = connection

    def create_project(self, project):
        """Créer un projet"""
        query = """
        MERGE (p:Project {id: $id})
        SET p.name = $name,
            p.description = $description,
            p.status = $status,
            p.start_date = $start_date
        RETURN p
        """
        with self.conn.get_session() as session:
            result = session.run(query, project.to_dict())
            record = result.single()
            if record:
                print(f"✅ Projet créé : {project.name}")
                return Project.from_node(record['p'])
        return None

    def get_project(self, project_id):
        """Récupérer un projet par ID"""
        query = """
        MATCH (p:Project {id: $id})
        RETURN p
        """
        with self.conn.get_session() as session:
            result = session.run(query, {'id': project_id})
            record = result.single()
            if record:
                return Project.from_node(record['p'])
        return None

    def list_all_projects(self):
        """Lister tous les projets"""
        query = """
        MATCH (p:Project)
        RETURN p
        ORDER BY p.start_date DESC
        """
        with self.conn.get_session() as session:
            result = session.run(query)
            return [Project.from_node(record['p']) for record in result]

    def delete_project(self, project_id):
        """Supprimer un projet"""
        query = """
        MATCH (p:Project {id: $id})
        DETACH DELETE p
        """
        with self.conn.get_session() as session:
            session.run(query, {'id': project_id})
            print(f"✅ Projet supprimé : {project_id}")

    def add_required_skill(self, project_id, skill_id, importance="High", minimum_level=3):
        """Ajouter une compétence requise au projet"""
        query = """
        MATCH (p:Project {id: $proj_id})
        MATCH (s:Skill {id: $skill_id})
        MERGE (p)-[r:REQUIRES]->(s)
        SET r.importance = $importance,
            r.minimum_level = $min_level
        RETURN p, r, s
        """
        with self.conn.get_session() as session:
            result = session.run(query, {
                'proj_id': project_id,
                'skill_id': skill_id,
                'importance': importance,
                'min_level': minimum_level
            })
            if result.single():
                print(f"✅ Compétence requise ajoutée au projet")
                return True
        return False

    def assign_employee(self, project_id, employee_id, role="Developer"):
        """Assigner un employé à un projet"""
        query = """
        MATCH (e:Employee {id: $emp_id})
        MATCH (p:Project {id: $proj_id})
        MERGE (e)-[r:WORKS_ON]->(p)
        SET r.role = $role
        RETURN e, r, p
        """
        with self.conn.get_session() as session:
            result = session.run(query, {
                'emp_id': employee_id,
                'proj_id': project_id,
                'role': role
            })
            if result.single():
                print(f"✅ Employé assigné au projet")
                return True
        return False

    def find_qualified_employees(self, project_id):
        """Trouver les employés qualifiés pour un projet"""
        query = """
        MATCH (p:Project {id: $proj_id})-[req:REQUIRES]->(s:Skill)
        MATCH (e:Employee)-[has:HAS_SKILL]->(s)
        WHERE has.proficiency_level >= req.minimum_level
        WITH e, COUNT(DISTINCT s) AS matched_skills, 
             AVG(has.proficiency_level) AS avg_level
        RETURN e.id AS employee_id,
               e.name AS name,
               e.position AS position,
               matched_skills,
               ROUND(avg_level * 10) / 10 AS average_proficiency
        ORDER BY matched_skills DESC, avg_level DESC
        """
        with self.conn.get_session() as session:
            result = session.run(query, {'proj_id': project_id})
            return [dict(record) for record in result]

    def get_project_team(self, project_id):
        """Récupérer l'équipe d'un projet"""
        query = """
        MATCH (e:Employee)-[r:WORKS_ON]->(p:Project {id: $id})
        RETURN e.name AS name, 
               e.position AS position,
               r.role AS role
        """
        with self.conn.get_session() as session:
            result = session.run(query, {'id': project_id})
            return [dict(record) for record in result]