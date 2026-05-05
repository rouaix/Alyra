from data_utils import load_csv, preprocess_dataframe
from filters import filter_dataframe
import pandas as pd

def process_and_filter(file, genre_filter, rating_range, year_range, search_title):
    try:
        # Gestion robuste de rating_range, quelle que soit sa forme 
        if not isinstance(rating_range, (list, tuple)) or len(rating_range) != 2:
            # Valeur unique = note minimum, max = 10
            min_rating = float(rating_range)
            max_rating = 10.0
        else:
            # C'est un tuple/list à 2 valeurs
            min_rating, max_rating = float(rating_range[0]), float(rating_range[1])

        # Gestion robuste de year_range, quelle que soit sa forme
        if not isinstance(year_range, (list, tuple)) or len(year_range) != 2:
            # Valeur unique = année minimum, max = 2026
            min_year = int(year_range)
            max_year = 2026
        else:
            # C'est un tuple/list à 2 valeurs
            min_year, max_year = int(year_range[0]), int(year_range[1])

        # Chargement et prétraitement des données
        df = load_csv(file)
        df = preprocess_dataframe(df)
        
        # Filtrage des données
        filtered_df = filter_dataframe(
            df,
            genre_filter,
            min_rating,
            max_rating,
            (min_year, max_year),
            search_title
        )

        # Creation du DataFrame de sortie avec les colonnes désirées pour affichage
        display_df = filtered_df[[
            "Series_Title", 
            "Genre", 
            "Released_Year", 
            "IMDB_Rating", 
            "Certificate", 
            "Runtime"
        ]].copy()

        # Conversion des colonnes en types appropriés pour l'affichage
        display_df["Released_Year"] = display_df["Released_Year"].astype(float)
        display_df["IMDB_Rating"] = display_df["IMDB_Rating"].astype(float)
        display_df["Runtime"] = display_df["Runtime"].astype(str)
        display_df.columns = [
            "Titre", 
            "Genre", 
            "Année de Sortie", 
            "Note IMDB", 
            "Certificats", 
            "Durée"
        ]   
    
        return display_df
    
    except Exception as e:
        print(f"Erreur dans process_and_filter : {e}")
        return pd.DataFrame({
            "Titre": [f"Erreur de traitement : {e}"],
            "Genre": [""],
            "Année de Sortie": [0],
            "Note IMDB": [0],
            "Certificats": [""],
            "Durée": [""]
        })  

