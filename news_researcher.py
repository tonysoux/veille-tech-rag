import feedparser
import requests
import time
from database import ChromaDBdatabase
import json
import os

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
# Configuration
def load_rss_feeds(file_path):
    try:
        with open(file_path, 'r') as f:
            feeds = [line.strip() for line in f if line.strip()]
            print(feeds)
        return feeds
    except FileNotFoundError:
        filename = file_path.split("/")[-1]
        print(f"Erreur : Le fichier {filename} est introuvable.")
        return []
    
def ask_ollama(article_title, article_summary):
    prompt = f"""
    Je suis jeune ingénieur en intelligence artificielle intéressé notamment par la vision par ordinateur.
    En tant qu'expert en veille technologique, analyse cette news :
    TITRE : {article_title}
    RÉSUMÉ : {article_summary}
    
    Réponds moi sous forme d'un json avec les champs suivants :

    1. L'enjeu principal en une phrase.
    2. Une note d'importance de 1 à 10 pour mon profil d'ingénieur IA.
    Réponds en français de manière concise.
    3. La date de publication si elle est disponible, sinon mets "Inconnue".

    Format de la réponse attendu: 

    {{
        "quick_resume": "string",
        "compatibility note": "integer",
        "publication_date": "string"
     }}
    """
    
    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }
    
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=300)
        #print(f"DEBUG RAW RESPONSE: {response.text}")

        result_json = response.json()
        final_text = result_json.get('response', "").strip()

        if not final_text:
            return "Erreur : Ollama a renvoyé une réponse vide."
            
        return final_text
    except Exception as e:
        return f"Erreur : {e}"

def start_veille():
    try:
        rss_feeds = load_rss_feeds("data/feeds.txt")
        print(f"Flux RSS chargé: {rss_feeds}")
    except Exception as e:
        print(f"Erreur lors du chargement des flux RSS : {e}")
        return

    print("\n ------- Démarrage de la veille technologique... -------")
    
    print("\n Initialisation de la base de données...")
    db = ChromaDBdatabase(collection_name="tech_news")
    for url in rss_feeds:
        print(f"\n--- Analyse du flux : {url} ---")
        feed = feedparser.parse(url)
        
        
        for entry in feed.entries[:3]:
            print("Vérification présence de l'article dans la base de données...")
            if db.verify_article(article_id=entry.id):
                print("article déjà présent, passage au suivant")
                continue
            print(f"\n Article : {entry.title}")
            print("Vérification présence de l'article dans la base de données...")
            if db.verify_article(article_id=entry.id):
                print("article déjà présent, passage au suivant")
                continue
            analysis_raw = ask_ollama(entry.title, entry.get("summary", ""))
            try:
                analysis = json.loads(analysis_raw)
            except json.JSONDecodeError:
                print(f"Erreur de décodage JSON : {analysis_raw}")
                continue
            print(f"Analyse IA : {analysis}")
            print(f"\n Enjeu principal de l'article: {analysis.get('quick_resume')}")
            print(f"\n Note: {analysis.get('compatibility_note')}/10")
            time.sleep(1) 
            analysis["title"] = entry.title
            analysis["link"] = entry.link  
            if analysis.get("compatibility_note", 0) < 5:
                print("Note trop basse, passage au suivant.")
                continue
            print("\n Ajout de l'article dans la base de données...")
            db.add_article(article_id=entry.id, title=entry.title, summary=entry.get("summary", ""), metadata=analysis)

    print("\n -------Veille technologique terminée-------")
    print(f"\n Nombre total d'articles dans la base de données: {db.get_number_of_articles()}")
    print("\n Titres des articles :")
    titles = db.get_all_article_titles()
    for title in titles:
        print(f"- {title}")
if __name__ == "__main__":
    start_veille()