"""
Module de connexion à Neo4j
Gère la connexion, la vérification et la fermeture
"""

from neo4j import GraphDatabase
from dotenv import load_dotenv
import os
import sys

# Charger les variables d'environnement
load_dotenv()


class Neo4jConnection:
    """Classe pour gérer la connexion à Neo4j"""

    def __init__(self):
        """Initialisation avec les paramètres de connexion"""
        self.uri = os.getenv("NEO4J_URI")
        self.user = os.getenv("NEO4J_USER")
        self.password = os.getenv("NEO4J_PASSWORD")
        self.database = os.getenv("NEO4J_DATABASE", "neo4j")
        self.driver = None

        # Vérifier que les variables sont définies
        if not all([self.uri, self.user, self.password]):
            print("❌ Erreur : Variables d'environnement manquantes dans .env")
            sys.exit(1)

    def connect(self):
        """
        Établir la connexion à Neo4j
        Returns:
            bool: True si connexion réussie, False sinon
        """
        try:
            self.driver = GraphDatabase.driver(
                self.uri,
                auth=(self.user, self.password)
            )
            print("✅ Connexion à Neo4j réussie!")
            return True
        except Exception as e:
            print(f"❌ Erreur de connexion à Neo4j : {e}")
            print("\n💡 Vérifications :")
            print("   1. Docker container est-il démarré ? (docker ps)")
            print("   2. URI correcte dans .env ? (bolt://localhost:7687)")
            print("   3. Mot de passe correct dans .env ?")
            return False

    def close(self):
        """Fermer proprement la connexion"""
        if self.driver:
            self.driver.close()
            print("🔌 Connexion à Neo4j fermée")

    def verify_connectivity(self):
        """
        Vérifier que la connexion fonctionne
        Returns:
            bool: True si la base répond, False sinon
        """
        try:
            with self.driver.session(database=self.database) as session:
                result = session.run("RETURN 1 AS test")
                record = result.single()
                return record["test"] == 1
        except Exception as e:
            print(f"❌ Erreur lors de la vérification : {e}")
            return False

    def get_session(self):
        """
        Obtenir une session Neo4j
        Returns:
            Session: Session Neo4j active
        """
        if not self.driver:
            raise Exception("Driver non initialisé. Appelez connect() d'abord.")
        return self.driver.session(database=self.database)

    def execute_query(self, query, parameters=None):
        """
        Exécuter une requête Cypher
        Args:
            query (str): Requête Cypher
            parameters (dict): Paramètres de la requête
        Returns:
            list: Liste des résultats
        """
        with self.get_session() as session:
            result = session.run(query, parameters or {})
            return [record.data() for record in result]

    def clear_database(self):
        """
        ⚠️ ATTENTION : Supprime TOUTES les données de la base
        Utiliser uniquement pour les tests
        """
        with self.get_session() as session:
            session.run("MATCH (n) DETACH DELETE n")
            print("🗑️ Base de données vidée")


# Singleton pour partager la connexion
_connection_instance = None

def get_connection():
    """
    Obtenir l'instance singleton de la connexion
    Returns:
        Neo4jConnection: Instance unique de connexion
    """
    global _connection_instance
    if _connection_instance is None:
        _connection_instance = Neo4jConnection()
        if not _connection_instance.connect():
            raise Exception("Impossible de se connecter à Neo4j")
    # Vérifier que le driver est bien initialisé
    elif _connection_instance.driver is None:
        if not _connection_instance.connect():
            raise Exception("Impossible de se connecter à Neo4j")
    return _connection_instance


# Test du module
if __name__ == "__main__":
    print("=== Test de connexion Neo4j ===\n")

    # Test 1 : Connexion
    conn = Neo4jConnection()
    if conn.connect():
        print("✅ Test 1 : Connexion réussie\n")

        # Test 2 : Vérification
        if conn.verify_connectivity():
            print("✅ Test 2 : Connectivité vérifiée\n")

            # Test 3 : Requête simple
            result = conn.execute_query("RETURN 'Hello Neo4j!' AS message")
            print(f"✅ Test 3 : Requête exécutée")
            print(f"   Résultat : {result[0]['message']}\n")

            # Test 4 : Informations sur la base
            info = conn.execute_query("""
                CALL dbms.components()
                YIELD name, versions, edition
                RETURN name, versions[0] AS version, edition
            """)
            print("✅ Test 4 : Informations Neo4j")
            for item in info:
                print(f"   {item['name']} - Version {item['version']} ({item['edition']})")

        # Fermeture
        conn.close()
        print("\n✅ Tous les tests sont passés!")
    else:
        print("❌ Échec de la connexion")
        sys.exit(1)