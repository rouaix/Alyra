La gestion des API avec FastAPI
FastAPI est un framework web moderne, rapide (haute performance), basé sur Python 3.7+ et sur type hints. 
Il permet de construire des API RESTful modernes avec peu de code, une bonne lisibilité, et une documentation automatique.
Méthodes HTTP prises en charge
@app.get() : lecture
@app.post() : création
@app.put() : mise à jour
@app.delete() : suppression
Sources : https://fastapi.tiangolo.com

FastAPI est synchronisé avec Swagger (et ReDoc) pour faciliter l'automatisation de la documentation en
lien avec les différentes méthodes utilisées pour requêter la donnée (CRUD).
Un serveur ASGI (worker) est nécessaire pour faire fonctionner FastAPI : uvicorn. 
C'est pourquoi il est nécessaire de l'installer en même temps que FastAPI pour déployer une configuration fonctionnelle.
Pour initialiser le serveur uvicorn, on utilise la commande suivante :
uvicorn main:app --reload
Sources : https://fastapi.tiangolo.com/fr/deployment/manually/?h=uvicorn