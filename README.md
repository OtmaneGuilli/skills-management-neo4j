# 🎯 Skills Management System avec Neo4j

Système de gestion de compétences utilisant une base de données orientée graphe Neo4j.

**Projet académique** - EHEI 5ème année - Module Bases de Données NoSQL

---

## 📋 Description

Application complète de gestion de compétences permettant de :
- ✅ Gérer les employés, compétences et projets (CRUD complet)
- ✅ Trouver les employés qualifiés pour un projet (matching intelligent)
- ✅ Visualiser les chemins d'apprentissage de compétences
- ✅ Analyser les relations entre entités avec Neo4j
- ✅ Interface CLI et Web

---

## 🛠️ Stack Technique

| Composant | Technologie |
|-----------|-------------|
| **Base de données** | Neo4j 5.15.0 |
| **Langage** | Python 3.13 |
| **Framework Web** | Flask 3.0.0 |
| **Interface CLI** | Rich |
| **Conteneurisation** | Docker |
| **Driver Neo4j** | neo4j-driver 5.15.0 |

---

## 📦 Installation

### Prérequis

- Python 3.9+ installé
- Docker installé et lancé
- Git installé

### 1️⃣ Cloner le projet
```bash
git clone https://github.com/VOTRE_USERNAME/skills-management-neo4j.git
cd skills-management-neo4j
```

### 2️⃣ Créer l'environnement virtuel

**Windows :**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux/Mac :**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3️⃣ Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4️⃣ Configurer l'environnement

Créez un fichier `.env` à la racine du projet :
```env
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=password123
NEO4J_DATABASE=neo4j
```

### 5️⃣ Lancer Neo4j avec Docker
```bash
docker-compose up -d
```

Vérifier que Neo4j est démarré :
```bash
docker ps
```

Vous devriez voir un container `neo4j-skills-db` avec le statut `Up`.

### 6️⃣ Charger les données de test
```bash
python tests/test_data.py
```

**Résultat attendu :**
```
✅ Connexion à Neo4j réussie!
🚀 Chargement des données de test...
📚 Création des compétences...
✅ Compétence créée : Python
...
✅ Données de test chargées avec succès !
```

---

## 🚀 Utilisation

### Interface CLI
```bash
python main.py
```

**Menu principal :**
- Gestion des Employés (CRUD)
- Gestion des Compétences (CRUD)
- Gestion des Projets (CRUD)
- Trouver des employés qualifiés
- Chemin d'apprentissage
- Statistiques

### Interface Web
```bash
python run_web.py
```

Puis ouvrir dans votre navigateur : **http://localhost:5000**

**Fonctionnalités Web :**
- Dashboard avec statistiques
- Liste et gestion des employés
- Liste des compétences
- Liste des projets
- Matching employés/projets

### Neo4j Browser

Pour visualiser le graphe directement :

1. Ouvrir : **http://localhost:7474**
2. Se connecter avec :
   - **Username :** `neo4j`
   - **Password :** `password123`

---

## 📊 Exemples de requêtes Cypher

### Visualiser tout le graphe
```cypher
MATCH (n)
RETURN n
LIMIT 50
```

### Employés maîtrisant Python (niveau 4+)
```cypher
MATCH (e:Employee)-[r:HAS_SKILL]->(s:Skill {name: "Python"})
WHERE r.proficiency_level >= 4
RETURN e.name AS Employé, r.proficiency_level AS Niveau
ORDER BY Niveau DESC
```

### Chemin d'apprentissage pour Machine Learning
```cypher
MATCH path = (s1:Skill)-[:PREREQUISITE_OF*]->(s2:Skill {name: "Machine Learning"})
RETURN path
```

### Projets et leurs équipes
```cypher
MATCH (e:Employee)-[r:WORKS_ON]->(p:Project)
RETURN p.name AS Projet, COLLECT(e.name) AS Équipe
```

---

## 📁 Structure du projet
```
skills-management/
├── config/                 # Configuration
├── database/               # Connexion Neo4j
│   └── connection.py
├── interface/              # Interface CLI
│   └── cli.py
├── models/                 # Modèles de données
│   ├── employee.py
│   ├── skill.py
│   └── project.py
├── services/               # Logique métier (CRUD)
│   ├── employee_service.py
│   ├── skill_service.py
│   └── project_service.py
├── static/                 # Assets web (CSS, JS)
│   ├── css/
│   └── js/
├── templates/              # Templates HTML
│   └── index.html
├── tests/                  # Tests et données
│   └── test_data.py
├── web/                    # Application Flask
│   └── app.py
├── .env                    # Variables d'environnement (à créer)
├── docker-compose.yml      # Configuration Docker
├── main.py                 # Point d'entrée CLI
├── run_web.py              # Point d'entrée Web
├── requirements.txt        # Dépendances Python
└── README.md               # Ce fichier
```

---

## 🎯 Modèle de données

### Nœuds (Nodes)

- **Employee** : `(id, name, email, position, experience_years)`
- **Skill** : `(id, name, category, difficulty_level, description)`
- **Project** : `(id, name, description, status, start_date)`

### Relations (Relationships)

- **HAS_SKILL** : `(Employee)-[proficiency_level, years_of_experience]->(Skill)`
- **REQUIRES** : `(Project)-[importance, minimum_level]->(Skill)`
- **WORKS_ON** : `(Employee)-[role, allocation_percentage]->(Project)`
- **PREREQUISITE_OF** : `(Skill)-[type, order]->(Skill)`

---

## 🔧 Commandes utiles

### Docker
```bash
# Démarrer Neo4j
docker-compose up -d

# Arrêter Neo4j
docker-compose down

# Voir les logs
docker-compose logs -f neo4j

# Redémarrer Neo4j
docker-compose restart
```

### Git
```bash
# Récupérer les dernières modifications
git pull

# Ajouter vos modifications
git add .
git commit -m "Description de vos modifications"
git push
```

---

## 🎓 Cas d'utilisation

### 1. Matching employés-projets

Trouver automatiquement les employés les plus qualifiés pour un projet en fonction :
- Des compétences requises
- Du niveau minimum demandé
- De l'expérience

### 2. Parcours d'apprentissage

Générer automatiquement le chemin optimal pour acquérir une compétence :
- Identifier les prérequis
- Ordre d'apprentissage
- Dépendances entre compétences

### 3. Analyse de compétences

- Compétences les plus demandées
- Employés multi-compétents
- Gaps de compétences dans l'organisation

---

## 👥 Équipe

- **Otmane** - Développement et architecture
- **Imane** - Développement et architecture

---

## 📚 Références

- [Neo4j Documentation](https://neo4j.com/docs/)
- [Cypher Query Language](https://neo4j.com/docs/cypher-manual/current/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Neo4j Python Driver](https://neo4j.com/docs/python-manual/current/)

---

## 📝 Licence

Projet académique - EHEI 2024-2025

---

## 🐛 Dépannage

### Erreur de connexion Neo4j
```bash
# Vérifier que Docker tourne
docker ps

# Redémarrer Neo4j
docker-compose restart
```

### Module non trouvé
```bash
# Réinstaller les dépendances
pip install -r requirements.txt
```

### Port déjà utilisé

Si le port 5000 ou 7474 est déjà utilisé, modifiez les ports dans `docker-compose.yml`.

---

## 📧 Contact

Pour toute question : guilliotmane@gmail.com