"""
Service Skill - Opérations CRUD pour les compétences
"""

from models.skill import Skill


class SkillService:
    """Service pour gérer les compétences"""

    def __init__(self, connection):
        self.conn = connection

    def create_skill(self, skill):
        """Créer une compétence"""
        query = """
        MERGE (s:Skill {id: $id})
        SET s.name = $name,
            s.category = $category,
            s.difficulty_level = $difficulty_level,
            s.description = $description
        RETURN s
        """
        with self.conn.get_session() as session:
            result = session.run(query, skill.to_dict())
            record = result.single()
            if record:
                print(f"✅ Compétence créée : {skill.name}")
                return Skill.from_node(record['s'])
        return None

    def get_skill(self, skill_id):
        """Récupérer une compétence par ID"""
        query = """
        MATCH (s:Skill {id: $id})
        RETURN s
        """
        with self.conn.get_session() as session:
            result = session.run(query, {'id': skill_id})
            record = result.single()
            if record:
                return Skill.from_node(record['s'])
        return None

    def list_all_skills(self):
        """Lister toutes les compétences"""
        query = """
        MATCH (s:Skill)
        RETURN s
        ORDER BY s.category, s.name
        """
        with self.conn.get_session() as session:
            result = session.run(query)
            return [Skill.from_node(record['s']) for record in result]

    def delete_skill(self, skill_id):
        """Supprimer une compétence"""
        query = """
        MATCH (s:Skill {id: $id})
        DETACH DELETE s
        """
        with self.conn.get_session() as session:
            session.run(query, {'id': skill_id})
            print(f"✅ Compétence supprimée : {skill_id}")

    def add_prerequisite(self, skill_id, prerequisite_skill_id, type="Mandatory"):
        """Ajouter un prérequis à une compétence"""
        query = """
        MATCH (s1:Skill {id: $prereq_id})
        MATCH (s2:Skill {id: $skill_id})
        MERGE (s1)-[r:PREREQUISITE_OF]->(s2)
        SET r.type = $type
        RETURN s1, r, s2
        """
        with self.conn.get_session() as session:
            result = session.run(query, {
                'skill_id': skill_id,
                'prereq_id': prerequisite_skill_id,
                'type': type
            })
            if result.single():
                print(f"✅ Prérequis ajouté")
                return True
        return False

    def get_skill_prerequisites(self, skill_id):
        """Récupérer les prérequis d'une compétence"""
        query = """
        MATCH (s1:Skill)-[:PREREQUISITE_OF]->(s2:Skill {id: $id})
        RETURN s1.name AS prerequisite
        """
        with self.conn.get_session() as session:
            result = session.run(query, {'id': skill_id})
            return [record['prerequisite'] for record in result]

    def get_learning_path(self, skill_name):
        """Obtenir le chemin d'apprentissage pour une compétence"""
        query = """
        MATCH path = (start:Skill)-[:PREREQUISITE_OF*]->(target:Skill {name: $name})
        WHERE NOT (start)-[:PREREQUISITE_OF]->()
        RETURN [node IN nodes(path) | node.name] AS learning_path
        ORDER BY length(path) DESC
        LIMIT 1
        """
        with self.conn.get_session() as session:
            result = session.run(query, {'name': skill_name})
            record = result.single()
            if record:
                return record['learning_path']
        return [skill_name]