# Configuration locale de l'application"

APP_TITLE = "Explorateur du répertoire national des élus"
APP_DESCRIPTION = "Une application qui permet d'explorer les données du répertoire national des élus"
APP_ICON = ""
APP_LAYOUT = "wide"
APP_INITIAL_SIDEBAR_STATE = "expanded"

# Définir le chemin des données
DATA_URL = "https://static.data.gouv.fr/resources/repertoire-national-des-elus-1/20251223-103336/elus-conseillers-municipaux-cm.csv"

# Chemin pour les fichiers json mis en cache
DEPT_COORDS_CACHE = "dept_coords_cache.json"
COMMUNE_COORDS_CACHE = "commune_coords_cache.json"

# Colonnes utiles
COLONNES_PRINCIPALES = [
    'Nom de l\'élu',
    'Prénom de l\'élu',
    'Libellé de la commune',
    'Libellé du département'
]

#  Paramètres de la carte centre de la France
MAP_CENTER = [46.603354, 1.888334]
MAP_ZOOM = 6

# Mapping des colonnes du fichier CSV
COLUMN_MAPPING = {
    "Code du département": "Code du département",
    "Libellé du département": "Libellé du département",
    "Code de la collectivité à statut particulier": "Code de la collectivité à statut particulier",
    "Libellé de la collectivité à statut particulier": "Libellé de la collectivité à statut particulier",
    "Code de la commune": "Code de la commune",
    "Libellé de la commune": "Libellé de la commune",
    "Nom de l'élu": "Nom de l'élu",
    "Prénom de l'élu": "Prénom de l'élu",
    "Code sexe": "Code sexe",
    "Date de naissance": "Date de naissance",
    "Code de la catégorie socio-professionnelle": "Code de la catégorie socio-professionnelle",
    "Libellé de la catégorie socio-professionnelle": "Libellé de la catégorie socio-professionnelle",
    "Date de début du mandat": "Date de début du mandat",
    "Libellé de la fonction": "Libellé de la fonction",
    "Date de début de la fonction": "Date de début de la fonction",
    "Code nationalité": "Code nationalité"
}

DEFAULT_DEPT_COORDS = {
    "Ain": [
        46.0667,
        5.3333
    ]
}