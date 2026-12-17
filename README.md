# Motivations

## Fonctionnalités

- **Multilingue (FR / EN / DE)** : changement de langue instantané sans rechargement de la page.
- **Base de données locale (SQLite)** : 150 motivations réparties équitablement (50 FR, 50 EN, 50 DE).
- **Intégration Unsplash (1 chance sur 4)** : 25 % du temps, l'application affiche une carte photo dédiée récupérée aléatoirement via l'API officielle d'Unsplash (avec un mode de secours si la clé API n'est pas renseignée).
- **Affichage adaptatif des photos** : les images conservent leurs proportions d'origine pour éviter tout rognage.
- **UX & animations fluides** :
  - Écran d'ouverture centré avec fondu et halo discret.
  - Transitions douces (fondu + flou) entre chaque contenu.
  - Barres de progression latérales animées et compteur de session (`DOSE #01`, `#02`, ...).
  - Mode sombre épuré et design responsive.

## Stack technique

- **Backend** : Python, Flask
- **Base de données** : SQLite3
- **Frontend** : HTML5, CSS3, JavaScript (Vanilla)
- **API externe** : Unsplash API (`requests`)
- **Configuration** : `python-dotenv`

## Structure du projet

```text
motivation-app/
├── app.py                  # Serveur Flask et route API /api/random
├── motivation.db           # Base de données SQLite
├── seed_50.py              # Script d'ajout des 50 motivations en anglais
├── seed_fr_de.py           # Script d'ajout des 50 motivations FR et 50 DE
├── requirements.txt        # Dépendances Python
├── .env                    # Clé API Unsplash (à ne pas publier sur Git)
├── templates/
│   └── index.html          # Page principale
└── static/
    ├── assets/
    │   └── logo.jpg        # Logo et favicon
    ├── css/
    │   └── style.css       # Styles et animations
    └── js/
        └── main.js         # Logique frontend, appels API et transitions

