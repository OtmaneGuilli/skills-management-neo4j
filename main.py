"""
Point d'entrée principal de l'application
Skills Management System avec Neo4j
"""

from interface.cli import CLI


def main():
    """Fonction principale"""
    try:
        app = CLI()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Application interrompue. Au revoir !")
    except Exception as e:
        print(f"\n❌ Erreur : {e}")


if __name__ == "__main__":
    main()