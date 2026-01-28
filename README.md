# Projet de veille technologique
## Table des matières

- 🪧 [Présentation](#présentation)
- 📦 [Stack Technique](#stacktechnique)
- 🚀 [Installation](#installation)
- 🛠️ [Utilisation](#utilisation)

## Présentation

Ce projet est une pipeline de veille technologique automatisé utilisant l'architecture RAG pour filtrer, stocker et interroger l'actualité de l'IA. 

Il peut cependant être réutilisé pour tout secteur.

Plus précisemment, il se constitue de deux parties:
- La première `news_researcher.py` permet la recherche de nouveaux articles dans des flux RSS pour les analyser par le LLM afin d'analyser la pertinence de l'article. Cela se traduit notamment par une note sur 10. Les articles ayant une note supérieure à 5 sont stockés dans une **base de données vectorielle**.

- La seconde `assistant.py` permet le raisonnement grâce à l'IA sur ces articles stockés.



## Stack Technique
- LLM : Ollama (Llama 3) pour l'analyse et la génération.

- Base de données Vectorielle : ChromaDB pour le stockage des embeddings correspondant aux articles.

- Langage : Python 3.11.

- Conteneurisation : Docker & Docker Compose.

- Sources : Flux RSS

## Installation

1. **Lancer l'infrastructure** (Containers Ollama et App) :
Pour créer les 2 conteneurs docker correpondants au serveur ollama et au conteneur issu du Dockerfile comprenant les bibliothèques nécéssaires au code:

``` 
docker-compose up -d --build
```

2. **Initialisation du modèle IA (Llama3)** :

Pour télécharger le model llama3 en local dans le serveur

``` 
docker exec -it ollama-server ollama pull llama3
``` 

## Utilisation

1. **Personnalisation des sources**

Éditez le fichier `feeds.txt` pour ajouter ou supprimer des flux RSS. 

2. **Lancer la collecte et l'analyse**

Pour lancer la veille: 

``` 
docker exec -it veille_app python news_researcher.py
```

3. **Interroger la base de connaissances**

Pour lancer l'assistant IA sur la base de données:
``` 
docker exec -it veille-app python assistant.py
```











