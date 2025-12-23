"""
Modèle Employee - Représente un employé/étudiant
"""


class Employee:
    """Classe représentant un employé"""

    def __init__(self, id, name, email, position, experience_years=0):
        self.id = id
        self.name = name
        self.email = email
        self.position = position
        self.experience_years = experience_years

    def to_dict(self):
        """Convertir en dictionnaire pour Neo4j"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'position': self.position,
            'experience_years': self.experience_years
        }

    @staticmethod
    def from_node(node):
        """Créer un Employee depuis un nœud Neo4j"""
        return Employee(
            id=node.get('id'),
            name=node.get('name'),
            email=node.get('email'),
            position=node.get('position'),
            experience_years=node.get('experience_years', 0)
        )

    def __str__(self):
        return f"Employee({self.id}, {self.name}, {self.position})"