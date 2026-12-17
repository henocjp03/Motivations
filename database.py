import sqlite3

DB_NAME = "motivation.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Création de la table principale
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contenus (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code_unique TEXT UNIQUE NOT NULL,
            type TEXT NOT NULL,
            langue TEXT NOT NULL,
            titre TEXT NOT NULL,
            contenu TEXT NOT NULL,
            resume TEXT NOT NULL,
            auteur TEXT DEFAULT 'Anonyme',
            date_ajout DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Données de départ (FR, EN, DE)
    exemples = [
        # --- FRANÇAIS ---
        (
            "MOT-FR-001",
            "citation",
            "fr",
            "La discipline bat le talent",
            "Tu n'as pas besoin d'être le plus intelligent de la pièce. Tu as juste besoin d'être celui qui ne lâche jamais quand ça devient difficile.",
            "La constance finit toujours par dépasser le talent brut.",
            "Mindset Daily"
        ),
        (
            "MOT-FR-002",
            "histoire",
            "fr",
            "Le bambou chinois",
            "Pendant cinq ans, tu arroses la graine de bambou et rien ne sort de terre. Tu crois que tu perds ton temps. Mais en réalité, sous le sol, il construit un réseau de racines gigantesque. La sixième année, il pousse de 25 mètres en six semaines. Ne juge pas tes progrès à ce qui se voit aujourd'hui.",
            "Les grands résultats se préparent longtemps dans l'ombre.",
            "Sagesse populaire"
        ),
        (
            "MOT-FR-003",
            "texte",
            "fr",
            "Commence avant d'être prêt",
            "La confiance ne vient pas avant l'action. Elle vient après. C'est en faisant le premier pas, même imparfait, que tu prouves à ton cerveau que tu es capable.",
            "L'action est le meilleur remède contre le doute.",
            "Mindset Daily"
        ),

        # --- ENGLISH ---
        (
            "MOT-EN-001",
            "citation",
            "en",
            "Discipline beats talent",
            "You don't need to be the smartest person in the room. You just need to be the one who never quits when things get hard.",
            "Consistency always outperforms raw talent in the long run.",
            "Mindset Daily"
        ),
        (
            "MOT-EN-002",
            "histoire",
            "en",
            "The Chinese Bamboo",
            "For five years, you water the bamboo seed and nothing breaks the soil. You think you're wasting your time. In reality, beneath the ground, it is building a massive root system. In the sixth year, it shoots up 25 meters in six weeks. Don't judge your progress by what's visible today.",
            "Massive results take time to grow beneath the surface.",
            "Folk wisdom"
        ),

        # --- DEUTSCH ---
        (
            "MOT-DE-001",
            "citation",
            "de",
            "Disziplin schlägt Talent",
            "Du musst nicht der Klügste im Raum sein. Du musst nur derjenige sein, der niemals aufgibt, wenn es schwierig wird.",
            "Beständigkeit ist langfristig stärker als reines Talent.",
            "Mindset Daily"
        ),
        (
            "MOT-DE-002",
            "texte",
            "de",
            "Fang einfach an",
            "Selbstvertrauen kommt nicht vor dem Handeln, sondern danach. Mit dem ersten, vielleicht unperfekten Schritt beweist du dir selbst, dass du es kannst.",
            "Handeln ist das beste Mittel gegen Zweifel.",
            "Mindset Daily"
        )
    ]

    # INSERT OR IGNORE évite les doublons si tu relances le script
    cursor.executemany("""
        INSERT OR IGNORE INTO contenus (code_unique, type, langue, titre, contenu, resume, auteur)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, exemples)

    conn.commit()
    conn.close()
    print(f"Base de données '{DB_NAME}' initialisée avec succès !")


if __name__ == "__main__":
    init_db()