#Image Python

FROM python:3.11.9

#Dossier de travail
WORKDIR /app

#Copie des dépendances uniquement pour optimiser la construction de l'image
COPY requirements.txt .

#Instalaltion des dépendances
RUN apt-get update && apt-get install -y libgomp1 && apt-get clean
RUN pip install --no-cache-dir -r requirements.txt

#Copie du reste des fichiers dans le conteneur
COPY . . 

#Définition du port
EXPOSE 7860

#Commande pour lancer l'application
CMD ["python","main.py"]

