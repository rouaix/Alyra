# pandas
# numpy
# fastapi
# sqlalchemy
# matplot
# matplotlib
# plotly =>top 36d et intéractif et personnalisation etc.
# pydantic
# streamlit


# Les collections en Python sont des structures de données qui permettent de stocker et de manipuler des groupes d'éléments. Voici quelques-unes des collections les plus couramment utilisées en Python :

# La liste (list) : Une liste est une collection ordonnée et modifiable d'éléments. Les éléments peuvent être de types différents.
ma_liste = [1, 2, 3, "quatre", "cinq"]
print("Liste :", ma_liste)

# Le tuple (tuple) : Un tuple est une collection ordonnée mais immuable d'éléments. Une fois créé, un tuple ne peut pas être modifié.
mon_tuple = (1, 2, 3, "quatre", "cinq")
print(mon_tuple[0]) # Accès au premier élément du tuple -1 = dernier élément
print("Tuple :", mon_tuple)

# Le dictionnaire (dict) : Un dictionnaire est une collection non ordonnée de paires clé-valeur. Les clés doivent être uniques.
mon_dictionnaire = {"nom": "Alice", "âge": 30, "ville": "Paris"}
print("Dictionnaire :", mon_dictionnaire)   
print(mon_dictionnaire["nom"]) # Accès à la valeur associée à la clé "nom"

# L'ensemble (set) : Un ensemble est une collection non ordonnée d'éléments uniques. Les ensembles ne permettent pas les doublons.
mon_ensemble = {1, 2, 3, 4, 5}  
print("Ensemble :", mon_ensemble)
mon_ensemble.add(6)  # Ajout d'un élément à l'ensemble
print("Ensemble après ajout :", mon_ensemble)       
mon_ensemble.add(3)  # Tentative d'ajout d'un doublon (ne sera pas ajouté)
print("Ensemble après tentative d'ajout d'un doublon :", mon_ensemble)
mon_ensemble.remove(2)  # Suppression d'un élément de l'ensemble
print("Ensemble après suppression :", mon_ensemble)
print(2 in mon_ensemble)  # Vérification de l'appartenance d'un élément à l'ensemble (False)
print(3 in mon_ensemble)  # Vérification de l'appartenance d'un élément à l'ensemble (True)

# Les collections en Python offrent une grande flexibilité pour le stockage et la manipulation des données, chacune ayant ses propres caractéristiques et utilisations spécifiques.
print("Liste après modification :", ma_liste)  # Modification de la liste
ma_liste.append("six")  # Ajout d'un élément à la liste 
print("Liste après ajout :", ma_liste)
ma_liste.remove(2)  # Suppression d'un élément de la liste
print("Liste après suppression :", ma_liste)        


# Les fonctions en Python sont des blocs de code réutilisables qui effectuent une tâche spécifique. Elles permettent de structurer le code, de le rendre plus lisible et de faciliter la maintenance. Voici comment définir et utiliser des fonctions en Python :
def ma_fonction(parametre1, parametre2):
    """Cette fonction prend deux paramètres et retourne leur somme."""
    resultat = parametre1 + parametre2
    return resultat 
# Appel de la fonction avec des arguments
somme = ma_fonction(5, 10)  
print("La somme est :", somme)  
# Vous pouvez également définir des fonctions avec des paramètres par défaut
def saluer(nom="Utilisateur"):
    """Cette fonction salue l'utilisateur par son nom."""
    print("Bonjour,", nom + "!")        
saluer()  # Appel de la fonction sans argument (utilise le paramètre par défaut)
saluer("Alice")  # Appel de la fonction avec un argument    
# Les fonctions peuvent également retourner plusieurs valeurs sous forme de tuple
def calculer_operations(a, b):
    """Cette fonction retourne la somme et le produit de deux nombres."""
    somme = a + b
    produit = a * b
    return somme, produit       
resultat_somme, resultat_produit = calculer_operations(3, 4)  
print("Somme :", resultat_somme)    
print("Produit :", resultat_produit)
# Les fonctions en Python peuvent également être définies à l'aide de fonctions lambda, qui sont des fonctions anonymes et concises.
carre = lambda x: x ** 2  # Fonction lambda pour calculer le carré d'un nombre
print("Le carré de 5 est :", carre(5))
# Les fonctions en Python sont des blocs de code réutilisables qui effectuent une tâche spécifique. Elles permettent de structurer le code, de le rendre plus lisible et de faciliter la maintenance. Voici comment définir et utiliser des fonctions en Python :
def ma_fonction(parametre1, parametre2):
    """Cette fonction prend deux paramètres et retourne leur somme."""
    resultat = parametre1 + parametre2
    return resultat 
   
   # les Qwargs et Kwargs
def exemple_args_kwargs(*args, **kwargs):
    """Cette fonction illustre l'utilisation de *args et **kwargs."""
    print("Arguments positionnels (args) :", args)
    print("Arguments nommés (kwargs) :", kwargs)        
exemple_args_kwargs(1, 2, 3, nom="Alice", âge=30)


import pandas as pd

data = {'Nom': ['Alice', 'Bob'], 'Age': [25, 30]}
df = pd.DataFrame(data)
print(df)

import matplotlib as plt
plt.plot([1,2,3],[4,5,6])
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Exemple de graphique")
plt.show()


distance_taxi_km = [1.6, 2.2, 3.4, 4.1, 5.6, 6.9, 7.1, 8.2, 9.7, 0.2]

dist_min = distance_taxi_km[0]
for dist in distance_taxi_km:
    if dist < dist_min:
        dist_min = dist

print("Le taxi le plus proche est à :", dist_min, "km")


id_taxi = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
prenom_taxi = ["Mario", "Luigi", "Peach", "Bowser", "Wario", "Yoshi", "Toad", "Daisy", "Donkey Kong", "Diddy Kong"]
distance_taxi_km = [1.6, 2.2, 3.4, 4.1, 5.6, 6.9, 7.1, 8.2, 9.7, 0.2]



id_taxi = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
prenom_taxi = ["Mario", "Luigi", "Peach", "Bowser", "Wario", "Yoshi", "Toad", "Daisy", "Donkey Kong", "Diddy Kong"]
distance_taxi_km = [1.6, 2.2, 3.4, 4.1, 5.6, 6.9, 7.1, 8.2, 9.7, 0.2]

i_min = 0
dist_min = distance_taxi_km[0]

for i in range(len(distance_taxi_km)):
    dist = distance_taxi_km[i]
    if dist < dist_min:
        dist_min = dist
        i_min = i

print("Le taxi le plus proche est à :", dist_min, "km")
print("Chauffeur du taxi :", prenom_taxi[i_min])




import math

# Fonction pour calculer la distance haversine
def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c

# Position de base
user_location = (48.8566, 2.3522)

taxis = [
    {"id": "TX001", "lat": 48.8570, "lon": 2.3500},
    {"id": "TX002", "lat": 48.8660, "lon": 2.3330},
    {"id": "TX003", "lat": 48.8000, "lon": 2.4000},
]

def find_closest_taxi(user_lat, user_lon, taxis):
    closest_taxi = None
    min_distance = float('inf')

    for taxi in taxis:
        distance = haversine(user_lat, user_lon, taxi["lat"], taxi["lon"])
        if distance < min_distance:
            min_distance = distance
            closest_taxi = taxi

    return closest_taxi, min_distance

# Lancer l'exécution
closest, distance = find_closest_taxi(user_location[0],user_location[1], taxis)
print(f"Taxie le plus proche : {closest['id']} à {distance:.2f} km")
