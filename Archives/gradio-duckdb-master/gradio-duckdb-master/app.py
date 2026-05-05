"""
Application Gradio pour requêter les données SIRENE avec DuckDB
"""

import gradio as gr
import duckdb
import pandas as pd
import logging
from typing import Tuple
from config import GRADIO_CONFIG, DUCKDB_CONFIG, EXAMPLE_QUERIES, SIRENE_URL

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SireneQueryEngine:
    # Moteur de requêtes pour les données SIRENE
    
    def __init__(self):
        self.connection = None
        

    def initialize_connection(self) -> bool:
        # Initialise la connexion DuckDB
        try:
            # Créer la connexion DuckDB
            self.connection = duckdb.connect()
            
            # Configurer DuckDB
            for key, value in DUCKDB_CONFIG.items():
                self.connection.execute(f"SET {key} = '{value}'")
            
            logger.info("Connexion DuckDB initialisée")
            return True
            
        except Exception as e:
            logger.error("Erreur lors de l'initialisation de DuckDB: %s", e)
            return False


    def execute_query(self, query: str) -> Tuple[pd.DataFrame, str]:
        # Exécute une requête SQL et retourne les résultats
        try:
            # Initialiser la connexion si nécessaire
            if not self.connection:
                if not self.initialize_connection():
                    return pd.DataFrame({'Erreur': ['Impossible d\'initialiser DuckDB']}), "error"
            
            # Validation basique de la requête
            query_lower = query.lower().strip()
            
            # Vérifier que la requête commence par SELECT
            if not query_lower.startswith('select'):
                return pd.DataFrame({'Erreur': ['Seules les requêtes SELECT sont autorisées']}), "error"
            
            # Remplacer 'sirene' par la lecture directe du fichier Parquet
            modified_query = query.replace('sirene', f"read_parquet('{SIRENE_URL}')")
            
            # Exécuter la requête
            result_df = self.connection.execute(modified_query).fetchdf()
            
            logger.info("Requête exécutée avec succès: %s lignes retournées", len(result_df))
            # ou logger.info(f"Requête exécutée avec succès: {len(result_df)} lignes retournées")
            return result_df, "success"
            
        except Exception as e:
            error_msg = f"Erreur SQL: {str(e)}"
            logger.error(error_msg)
            return pd.DataFrame({'Erreur': [error_msg]}), "error"


    def get_table_info(self) -> str:
        # Retourne des informations sur la table SIRENE
        try:
            # Initialiser la connexion si nécessaire
            if not self.connection:
                if not self.initialize_connection():
                    return "Impossible d'initialiser DuckDB"
            
            # Obtenir le schéma de la table
            schema_query = f"DESCRIBE SELECT * FROM read_parquet('{SIRENE_URL}')"
            schema_result = self.connection.execute(schema_query).fetchdf()
            
            # Obtenir le nombre total d'enregistrements
            count_query = f"SELECT COUNT(*) as total FROM read_parquet('{SIRENE_URL}')"
            count_result = self.connection.execute(count_query).fetchone()
            
            info = "**Table SIRENE**\n\n"
            info += f"**Source:** {SIRENE_URL}\n\n"
            info += f"**Nombre total d'enregistrements:** {count_result[0]:,}\n\n"
            info += "**Colonnes disponibles:**\n"
            
            for _, row in schema_result.iterrows():
                info += f"- `{row['column_name']}` ({row['column_type']})\n"
            
            # Ajouter des exemples de requêtes avec les vrais noms de colonnes
            info += "\n**Exemples de requêtes utiles:**\n"
            info += "```sql\n"
            info += "-- Aperçu des données\n"
            info += "SELECT * FROM sirene LIMIT 10\n\n"
            info += "-- Compter les entreprises par commune\n"
            info += "SELECT codeCommuneEtablissement, COUNT(*) as nb_entreprises\n"
            info += "FROM sirene GROUP BY codeCommuneEtablissement\n"
            info += "ORDER BY nb_entreprises DESC LIMIT 10\n\n"
            info += "```\n"
            
            return info
            
        except Exception as e:
            return f"Erreur lors de la récupération des informations: {e}"

# Instance globale du moteur de requêtes
query_engine = SireneQueryEngine()

# Fonction wrapper pour Gradio
def execute_sql_query(query: str) -> Tuple[pd.DataFrame, str]:
    return query_engine.execute_query(query)


# Fonction wrapper pour obtenir le schéma de la table
def get_table_schema() -> str:
    return query_engine.get_table_info()


# Crée l'interface Gradio simplifiée
def create_interface():
    with gr.Blocks(
        title=GRADIO_CONFIG["title"],
        theme=GRADIO_CONFIG["theme"]
    ) as demo:        
        gr.Markdown(f"""
        # {GRADIO_CONFIG["title"]}
        
        {GRADIO_CONFIG["description"]}
        
        **📊 Source des données:** `{SIRENE_URL}`
        
        **Instructions:**
        - Entrez votre requête SQL dans la zone de texte ci-dessous
        - Utilisez `SELECT` pour interroger les données
        - Les données sont chargées directement depuis le fichier Parquet en ligne
        - Les résultats s'afficheront dans le tableau en bas
        """)
        
        with gr.Row():
            with gr.Column(scale=2):
                query_input = gr.Textbox(
                    label="Requête SQL",
                    placeholder="Exemple: SELECT * FROM sirene LIMIT 10",
                    lines=5,
                    value=EXAMPLE_QUERIES[0]
                )
                
                with gr.Row():
                    execute_btn = gr.Button("Exécuter", variant="primary")
                    clear_btn = gr.Button("Effacer")
                    schema_btn = gr.Button("Afficher le schéma")
                
                # Boutons d'exemples de requêtes
                gr.Markdown("**Exemples de requêtes:**")
                example_buttons = []
                for i, example in enumerate(EXAMPLE_QUERIES):
                    btn = gr.Button(f"Exemple {i+1}", size="sm")
                    example_buttons.append(btn)
            
            with gr.Column(scale=1):
                schema_output = gr.Markdown("Cliquez sur 'Afficher le schéma' pour voir la structure des données")
        
        # Zone de résultats
        result_output = gr.Dataframe(
            label="Résultats de la requête",
            interactive=True,
            wrap=True
        )
        
        # Zone de statut
        status_output = gr.Textbox(
            label="Statut",
            value="Prêt à exécuter des requêtes",
            interactive=False
        )
        
        # Événements
        def execute_query_wrapper(query):
            df, status = execute_sql_query(query)
            status_msg = "Requête exécutée avec succès" if status == "success" else "Erreur lors de l'exécution"
            return df, status_msg


        def clear_query():
            return ""


        def show_schema():
            return get_table_schema()


        # Connexions des événements
        execute_btn.click(
            fn=execute_query_wrapper,
            inputs=query_input,
            outputs=[result_output, status_output]
        )
        
        clear_btn.click(
            fn=clear_query,
            outputs=query_input
        )
        
        schema_btn.click(
            fn=show_schema,
            outputs=schema_output
        )
        
        # Connexions des boutons d'exemples
        for i, btn in enumerate(example_buttons):
            btn.click(
                fn=lambda x=EXAMPLE_QUERIES[i]: x,
                outputs=query_input
            )
    
    return demo


# Fonction principale
def main():
    logger.info("Démarrage de l'application DuckDB-Gradio SIRENE")
    
    # Créer et lancer l'interface
    demo = create_interface()
    
    demo.launch(
        server_name=GRADIO_CONFIG["server_name"],
        server_port=GRADIO_CONFIG["server_port"],
        share=False
    )

if __name__ == "__main__":
    main()
