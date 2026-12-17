import os
import random
import sqlite3
import requests
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify

load_dotenv()

app = Flask(__name__)
DB_NAME = "motivation.db"

UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_ACCESS_KEY", "").strip()
SEARCH_TERMS = [
    "success", "discipline", "mountain summit",
    "sunrise focus", "ambition", "minimalist workspace"
]

FALLBACK_IMAGES = [
    "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?auto=format&fit=crop&w=1000&q=80",
    "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1000&q=80",
    "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=1000&q=80",
    "https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1000&q=80"
]

PHOTO_LABELS = {
    "fr": ("Inspiration visuelle", "Laisse cette image te rappeler ton objectif du jour."),
    "en": ("Visual Inspiration", "Let this image remind you of your goal today."),
    "de": ("Visuelle Inspiration", "Lass dich von diesem Bild an dein heutiges Ziel erinnern.")
}


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def fetch_random_image():
    """Récupère une photo aléatoire Unsplash + nom du photographe."""
    if not UNSPLASH_ACCESS_KEY:
        return random.choice(FALLBACK_IMAGES), "Unsplash"

    query = random.choice(SEARCH_TERMS)
    headers = {"Authorization": f"Client-ID {UNSPLASH_ACCESS_KEY}"}
    url = f"https://api.unsplash.com/photos/random?query={query}&orientation=landscape"

    try:
        resp = requests.get(url, headers=headers, timeout=4)
        if resp.status_code == 200:
            photo = resp.json()
            img_url = photo.get("urls", {}).get("regular", random.choice(FALLBACK_IMAGES))
            author = photo.get("user", {}).get("name", "Unsplash")
            return img_url, author
        else:
            print(f"Erreur Unsplash ({resp.status_code}) : {resp.text}")
    except Exception as e:
        print(f"Erreur API Unsplash : {e}")

    return random.choice(FALLBACK_IMAGES), "Unsplash"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/random")
def get_random_content():
    lang = request.args.get("lang", "fr").lower()
    exclude = request.args.get("exclude", "")

    if lang not in ("fr", "en", "de"):
        lang = "fr"

    # 1 chance sur 4 (25%) : renvoie une CARTE PHOTO dédiée (en dehors des 50 textes)
    if random.random() < 0.25:
        img_url, author = fetch_random_image()
        title, summary = PHOTO_LABELS[lang]
        return jsonify({
            "code_unique": f"IMG-{random.randint(1000, 9999)}",
            "type": "photo",
            "langue": lang,
            "titre": title,
            "contenu": "",
            "resume": summary,
            "auteur": author,
            "image_url": img_url
        })

    # 3 chances sur 4 (75%) : renvoie un des 50 textes de la base SQLite
    conn = get_db_connection()
    row = conn.execute(
        "SELECT code_unique, type, langue, titre, contenu, resume, auteur "
        "FROM contenus WHERE langue = ? AND code_unique != ? ORDER BY RANDOM() LIMIT 1",
        (lang, exclude)
    ).fetchone()

    if row is None:
        row = conn.execute(
            "SELECT code_unique, type, langue, titre, contenu, resume, auteur "
            "FROM contenus WHERE langue = ? ORDER BY RANDOM() LIMIT 1",
            (lang,)
        ).fetchone()
    conn.close()

    if row is None:
        return jsonify({"error": "Aucun contenu trouvé."}), 404

    data = dict(row)
    data["image_url"] = ""
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)
    