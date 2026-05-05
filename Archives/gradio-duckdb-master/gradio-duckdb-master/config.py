"""
Configuration pour l'application DuckDB-Gradio SIRENE
"""

# URL du fichier parquet SIRENE
SIRENE_URL = "https://static.data.gouv.fr/resources/sirene-geolocalise-parquet/20240107-143656/sirene2024-geo.parquet"

# Configuration de l'application Gradio
GRADIO_CONFIG = {
    "title": "Interface de Requêtage DuckDB - Données SIRENE",
    "description": "Exécutez des requêtes SQL sur les données SIRENE géolocalisées",
    "theme": "default",
    "server_port": 7860,
    "server_name": "0.0.0.0"
}

# Configuration DuckDB
DUCKDB_CONFIG = {
    "memory_limit": "1GB",
    "threads": 4
}

# Exemples de requêtes SQL
EXAMPLE_QUERIES = [
    "SELECT * FROM sirene LIMIT 10",
    "SELECT COUNT(*) as total_entreprises FROM sirene",
    "SELECT codeCommuneEtablissement, COUNT(*) as nb_entreprises FROM sirene GROUP BY codeCommuneEtablissement ORDER BY nb_entreprises DESC LIMIT 10"
]
