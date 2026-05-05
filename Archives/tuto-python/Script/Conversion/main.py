# Script de conversion PNG > WebP
# Pour activer l'env => .venv/Scripts/activate 
from conversion import convert_png_to_webp

if __name__ == "__main__":
    dossier_source = "images"
    dossier_destination = "export"
    
    convert_png_to_webp(dossier_source, dossier_destination)
