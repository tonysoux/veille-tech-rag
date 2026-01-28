import os
import requests
from database import ChromaDBdatabase

# Configuration
DB_PATH = "./chromadb_data" 
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")


# On initialise la connexion à la base
db = ChromaDBdatabase(collection_name="tech_news")

def format_context(results):
    context_parts = []
    
    for i in range(len(results['documents'][0])):
        text = results['documents'][0][i]
        meta = results['metadatas'][0][i]
        
        
        source_info = f"[Source: {meta.get('title')}]"
        context_parts.append(f"{source_info}\n{text}")
    
    return "\n\n---\n\n".join(context_parts)

def generate_answer(question: str, context: str) -> str:
    prompt = f"""
    Tu es un assistant expert en IA et en Vision par ordinateur.
    Ton rôle est de m'aider à trouver des articles pertinants en fonction de mes questions à partir du contexte suivant :
    CONTEXTE : {context}
    QUESTION : {question}
    CONSIGNES :
    1. Réponds uniquement en te basant sur le contexte fourni.
    2. Si le contexte ne contient pas la réponse, dis explicitement que tu n'as pas l'information dans ta base de veille.
    3. Cite les titres des articles utilisés dans ta réponse.
    4. Réponds en français et de manière détaillée. 
    """

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    try: 
        response = requests.post(OLLAMA_URL, json=payload, timeout=100)
        return response.json().get('response', "Pas de réponse.")
    except Exception as e:
        return f"Erreur : {e}"
    
def assistant():
    print(" Assisant de recherches dans la base de données d'articles IA démarré.")
    while True:
        question = input("\n Pose ta question (ou tape 'exit' pour quitter) :")
        if question.lower() == 'exit':
            print("Assistant terminé.")
            break
        
        
        print(" Recherche dans la base de données...")
        results = db.contextual_search(query=question, n_results=5)
        
        
        if not results['ids'] or len(results['ids'][0]) == 0:
            print(" Aucun article correspondant trouvé en base.")
            continue

        context = format_context(results)
        print(f"\n Contexte extrait :\n{context}\n")

        answer = generate_answer(question, context)
        print(f"\n Question posée : {question}\n")
        print(f" Réponse de l'assistant : {answer}\n")
        
if __name__ == "__main__":
    assistant()