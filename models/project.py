"""
Modèle Project - Représente un projet
"""

from datetime import date


class Project:
    """Classe représentant un projet"""

    def __init__(self, id, name, description, status="Planning", start_date=None):
        self.id = id
        self.name = name
        self.description = description
        self.status = status
        self.start_date = start_date or date.today().isoformat()

    def to_dict(self):
        """Convertir en dictionnaire pour Neo4j"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'status': self.status,
            'start_date': self.start_date
        }

    @staticmethod
    def from_node(node):
        """Créer un Project depuis un nœud Neo4j"""
        return Project(
            id=node.get('id'),
            name=node.get('name'),
            description=node.get('description'),
            status=node.get('status', 'Planning'),
            start_date=node.get('start_date')
        )

    def __str__(self):
        return f"Project({self.id}, {self.name}, {self.status})"