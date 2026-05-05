# Gradio est une librairie extrêmement pratique pour déployer une application rapidement.
# Interface graphique intégrée
# gradio.app
# Installation : pip install gradio
# Installation : pip install pandas


import gradio as gr
import os
from processing import process_and_filter

#Définition du chemin vers le fichier CSV par défault
DEFAUT_CSV_PATH = os.path.join(os.path.dirname(__file__), "imdb_top_1000.csv")

with gr.Blocks() as demo:
    gr.Markdown(""""
    Explorer le Top 1000 IMDB - Films & Séries
    Cet outil vous permet de filtrer et d'explorer le top 1000 des films et séries selon divers critères tels que le genre, l'année de sortie, la note IMDB, et plus encore.
    """)

    with gr.Row():
        with gr.TabItem("Filtres"):
            with gr.Row():
                with gr.Column(scale=3):
                    search_title = gr.Textbox(
                        label="Recherche par Titre", 
                        placeholder="Entrez un mot-clé..."
                        )
                    with gr.Row():
                        genre_dropdown = gr.Dropdown(
                            label="Genre", 
                            choices=[
                                "Tous", "Action", "Adventure", "Animation", "Biography", "Comedy", 
                                "Crime", "Documentary", "Drama", "Family", "Fantasy", 
                                "History", "Horror", "Music", "Musical", "Mystery", 
                                "Romance", "Sci-Fi", "Sport", "Thriller", "War", "Western"
                            ],
                            value = "Tous",
                            multiselect=True
                        )
                    rating_slider = gr.Slider(
                        minimum=1,
                        maximum=10,
                        value=7,
                        step=0.1,
                        label="Note IMDB minimum"
                    )
                    year_slider = gr.Slider(
                        minimum=1920,
                        maximum=2026,
                        value=1920,
                        step=1,
                        label="Année de sortie minimum"
                    )
                    
                    btn = gr.Button("Afficher les Résultats ", variant="primary")
                
            gr.Markdown("""
                    ### Conseils d'utilisation : 
                    - Plus vous ajoutez de filtres, plus les résultats seront précis.
                    - Les films sont classés par note IMDB décroissante par défaut.
                    - Utilisez la barre de défilement pour explorer tous les résultats.
                    """)
        
        with gr.TabItem("À propos"):
            gr.Markdown("""
            ### À propos de cet application
                        
            Cette application à été créée avec Gradio pour démontrer comment construire une interface utilisateur interactive pour explorer un ensemble de données de films.
                        
            ### Structure des données
            La base de données contient les informations suivantes pour chaque film/série :
            - **Titre** : Le nom du film ou de la série.
            - **Genre** : Le ou les genres associés au film/série.
            - **Année de Sortie** : L'année où le film/série a été initialement publié.
            - **Note IMDB** : La note moyenne attribuée par les utilisateurs d'IMDB.
            - **Cerficats** : Les classifications de contenu (ex : PG-13, R).
            - **Durée** : La durée totale du film/série en minutes.

            ### Source de données
            Les données utilisées dans cette application proviennent du site [IMDB](https://www.imdb.com/chart/top) et ont été compilées pour inclure les 1000 films et séries les mieux notés.
            """)            
        
    # Zone d'affichage des résultats avec défilement
    output = gr.Dataframe(
        headers=["Titre", "Genre", "Année de Sortie", "Note IMDB", "Certificats", "Durée"],
        datatype=["str", "str", "int", "float", "str", "str"],
        label="Résultats",

    )

    # Fonction pour filtrer les données
    def filter_data(genre_filter, rating_range, year_range, search_title):
        return process_and_filter(
            DEFAUT_CSV_PATH,
            genre_filter,
            rating_range,
            year_range,
            search_title
        )   

    # Configuration de l'évement du bouton
    btn.click(  
        fn=filter_data,
        inputs=[genre_dropdown, rating_slider, year_slider, search_title],
        outputs=output
    )

    # Chargement des données par défaut au démarrage
    demo.load(
        fn=filter_data,
        inputs=[
            gr.State(value=["Tous"]),  # Genre par défaut (liste car multiselect)
            gr.State(value=7),  # Note IMDB minimum par défaut    
            gr.State(value=1920),  # Année de sortie minimum par défaut
            gr.State(value="")  # Recherche par titre par défaut    
        ],
        outputs=output
    )   

# Lancement de l'application
demo.launch(server_name="0.0.0.0", server_port=7860)