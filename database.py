import chromadb


class ChromaDBdatabase:
    def __init__(self, collection_name: str):
        self.client = chromadb.PersistentClient(path="./data/chromadb_data")
        self.collection = self.client.get_or_create_collection(name=collection_name)

    def add_article(self, article_id: str, title: str, summary: str, metadata: dict = None):
        self.collection.add(
            documents=[f"{title}: {summary}"],
            metadatas=[metadata],
            ids=[article_id]
        )

    def verify_article(self, article_id: str) -> bool:
        results = self.collection.get(ids=[article_id])
        return len(results['ids']) > 0
    
    def get_all_articles(self):
        results = self.collection.get()
        return results
    
    def contextual_search(self, query: str, n_results: int = 5):
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )

        return results
    
    def get_all_article_titles(self):
        results = self.collection.get()
        titles = [meta.get('title', 'No Title') for meta in results['metadatas']]
        return titles
    
    def get_number_of_articles(self) -> int:
        results = self.collection.get()
        return len(results['ids'])