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

- 



## Stack Technique
- LLM : Ollama (Llama 3) pour l'analyse et la génération.

- Base de données Vectorielle : ChromaDB pour le stockage des embeddings.

- Langage : Python 3.11.

- Conteneurisation : Docker & Docker Compose.

- Sources : Flux RSS

## Installation
Pour démarrer le serveur ollama local:

``` 
docker-compose up -d --build
```

Pour installer les bibliothèques nécéssaires au projet:
``` 
pip install requirements.txt
```





