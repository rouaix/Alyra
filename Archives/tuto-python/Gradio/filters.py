import pandas as pd

def filter_dataframe(df, genre, min_rating,max_rating,year_range,search_title):
    try:
        # Créer une copie pour respecter les bonnes pratiques pandas
        filtered_df = df.copy()

        # Filtre de recherche par titre
        if search_title and len(str(search_title).strip()) > 0:
            filtered_df = filtered_df[filtered_df["Series_Title"].str.contains(search_title, case=False, na=False, regex=False)]

        # Filtre par genre
        # Filtre par genre
        if genre:
            # Si genre est une chaîne (cas 'Tous' par défaut ou multiselect=False), on transforme en liste
            if isinstance(genre, str):
                genre = [genre]
            
            # Si "Tous" n'est pas sélectionné et qu'il y a des genres
            if "Tous" not in genre and len(genre) > 0:
                genre_pattern = "|".join(genre)
                filtered_df = filtered_df[filtered_df["Genre"].str.contains(genre_pattern, case=False, na=False)] 

        # S'assurer que les valeurs de rating sont des nombres
        min_rating = float(min_rating) if min_rating is not None else 0
        max_rating = float(max_rating) if max_rating is not None else 10

        # Filtre par plage de notes IMDB
        filtered_df = filtered_df[
            (filtered_df["IMDB_Rating"] >= min_rating) & 
            (filtered_df["IMDB_Rating"] <= max_rating)
            ]

        # S'assurer que les valeurs de year_range sont des nombres
        min_year, max_year = year_range
        min_year = int(min_year) if min_year is not None else 1900
        max_year = int(max_year) if max_year is not None else 2026

        # Filtre par plage d'années de sortie
        filtered_df = filtered_df[
            (filtered_df["Released_Year"] >= min_year) & 
            (filtered_df["Released_Year"] <= max_year)
            ]   

        # Tri par note (décroissante) et réinitialisation des index
        filtered_df = filtered_df.sort_values(by="IMDB_Rating", ascending=False).reset_index(drop=True)

        # Si aucun résultat après filtrage, ajouter un message
        if filtered_df.empty:
            filtered_df = pd.DataFrame({
                "Series_Title": ['Aucun résultat trouvé.'],
                "Genre": [""],
                "Released_Year": [0],
                "IMDB_Rating": [0],
                "Certificate": [""],
                "Runtime": [""]
            })
        
        return filtered_df

    except Exception as e:
        with open("debug_error.log", "a") as f:
            f.write(f"Error in filters.py: {e}\n")
        print(f"Erreur lors du filtrage du DataFrame : {e}")
        # Retourner un message d'erreur dans un DataFrame
        return pd.DataFrame({
            "Series_Title": [f"Erreur de filtrage : {e}"],
            "Genre": [""],
            "Released_Year": [0],
            "IMDB_Rating": [0],
            "Certificate": [""],
            "Runtime": [""]
        })