import pandas as pd
import os

def load_csv(file):
    """
    Charge un fichier CSV et retourne un DataFrame pandas.
    """
    try:
        # Chargement du fichier CSV
        if isinstance(file, str) and os.path.isfile(file):
           return pd.read_csv(file) 
        else:
           print("Le fichier spécifié n'existe pas.")
           return pd.DataFrame(columns=["Series_Title", "Genre", "Released_Year", "IMDB_Rating", "Certificate", "Runtime"])
    except Exception as e:
        print(f"Erreur lors du chargement du fichier CSV : {e}")
        return pd.DataFrame(columns=["Series_Title", "Genre", "Released_Year", "IMDB_Rating", "Certificate", "Runtime"])

def preprocess_dataframe(df):
    """
    Prétraite le DataFrame pour assurer des de données cohérentes et gérer les valeurs manquantes.
    """
    try:
        # Créer une copie popur respecter les bonnes pratiques pandas
        df = df.copy()

        # S'assurer que tous les noms de colonnes sont sans espaces
        df.columns = df.columns.str.strip()

        #Convertir les colonnes numériques en types appropriés
        df["IMDB_Rating"] = pd.to_numeric(df["IMDB_Rating"], errors='coerce')
        df["Released_Year"] = pd.to_numeric(df["Released_Year"], errors='coerce')

        # Supprimer les lignes avec des valeurs manquantes dans les colonnes critiques
        df = df.dropna(subset=["Released_Year", "IMDB_Rating"])

        # Remplir les valeurs manquantes dans d'autres colonnes avec des valeurs par défaut
        df["Genre"] = df["Genre"].fillna("Non catégorisé")
        df["Certificate"] = df["Certificate"].fillna("Non classé")
        df["Runtime"] = df["Runtime"].fillna("Inconnue")

        return df
    except Exception as e:
        print(f"Erreur lors du prétraitement du DataFrame : {e}")
        return df