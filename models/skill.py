"""
Modèle Skill - Représente une compétence
"""


class Skill:
    """Classe représentant une compétence"""

    def __init__(self, id, name, category, difficulty_level="Intermediate", description=""):
        self.id = id
        self.name = name
        self.category = category
        self.difficulty_level = difficulty_level
        self.description = description

    def to_dict(self):
        """Convertir en dictionnaire pour Neo4j"""
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'difficulty_level': self.difficulty_level,
            'description': self.description
        }

    @staticmethod
    def from_node(node):
        """Créer un Skill depuis un nœud Neo4j"""
        return Skill(
            id=node.get('id'),
            name=node.get('name'),
            category=node.get('category'),
            difficulty_level=node.get('difficulty_level', 'Intermediate'),
            description=node.get('description', '')
        )

    def __str__(self):
        return f"Skill({self.id}, {self.name}, {self.category})"