"""
Service Employee - Opérations CRUD pour les employés
"""

from models.employee import Employee


class EmployeeService:
    """Service pour gérer les employés"""

    def __init__(self, connection):
        self.conn = connection

    def create_employee(self, employee):
        """Créer un employé"""
        query = """
        MERGE (e:Employee {id: $id})
        SET e.name = $name,
            e.email = $email,
            e.position = $position,
            e.experience_years = $experience_years
        RETURN e
        """
        with self.conn.get_session() as session:
            result = session.run(query, employee.to_dict())
            record = result.single()
            if record:
                print(f"✅ Employé créé : {employee.name}")
                return Employee.from_node(record['e'])
        return None

    def get_employee(self, employee_id):
        """Récupérer un employé par ID"""
        query = """
        MATCH (e:Employee {id: $id})
        RETURN e
        """
        with self.conn.get_session() as session:
            result = session.run(query, {'id': employee_id})
            record = result.single()
            if record:
                return Employee.from_node(record['e'])
        return None

    def list_all_employees(self):
        """Lister tous les employés"""
        query = """
        MATCH (e:Employee)
        RETURN e
        ORDER BY e.name
        """
        with self.conn.get_session() as session:
            result = session.run(query)
            return [Employee.from_node(record['e']) for record in result]

    def update_employee(self, employee_id, **kwargs):
        """Mettre à jour un employé"""
        set_clauses = ', '.join([f"e.{key} = ${key}" for key in kwargs.keys()])
        query = f"""
        MATCH (e:Employee {{id: $id}})
        SET {set_clauses}
        RETURN e
        """
        params = {'id': employee_id, **kwargs}

        with self.conn.get_session() as session:
            result = session.run(query, params)
            record = result.single()
            if record:
                print(f"✅ Employé mis à jour : {employee_id}")
                return Employee.from_node(record['e'])
        return None

    def delete_employee(self, employee_id):
        """Supprimer un employé"""
        query = """
        MATCH (e:Employee {id: $id})
        DETACH DELETE e
        """
        with self.conn.get_session() as session:
            session.run(query, {'id': employee_id})
            print(f"✅ Employé supprimé : {employee_id}")

    def add_skill_to_employee(self, employee_id, skill_id, proficiency_level=3, years_of_experience=1):
        """Ajouter une compétence à un employé"""
        query = """
        MATCH (e:Employee {id: $emp_id})
        MATCH (s:Skill {id: $skill_id})
        MERGE (e)-[r:HAS_SKILL]->(s)
        SET r.proficiency_level = $proficiency,
            r.years_of_experience = $years
        RETURN e, r, s
        """
        with self.conn.get_session() as session:
            result = session.run(query, {
                'emp_id': employee_id,
                'skill_id': skill_id,
                'proficiency': proficiency_level,
                'years': years_of_experience
            })
            if result.single():
                print(f"✅ Compétence ajoutée à l'employé {employee_id}")
                return True
        return False

    def get_employee_skills(self, employee_id):
        """Récupérer les compétences d'un employé"""
        query = """
        MATCH (e:Employee {id: $id})-[r:HAS_SKILL]->(s:Skill)
        RETURN s.name AS skill, 
               r.proficiency_level AS level,
               r.years_of_experience AS years
        ORDER BY r.proficiency_level DESC
        """
        with self.conn.get_session() as session:
            result = session.run(query, {'id': employee_id})
            return [dict(record) for record in result]