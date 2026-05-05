# **numpy** : pour les calculs numériques
# **pandas** : pour la manipulation de données
# **matplotlib** : pour la visualisation
# **scikit-learn** : notre bibliothèque principale de ML

import sys
import platform
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sklearn

print("Python:", sys.version.split()[0])
print("Platform:", platform.platform())
print("Numpy:", np.__version__)
print("Pandas:", pd.__version__)
print("Scikit-learn:", sklearn.__version__)
print("\nToutes les bibliothèques sont installées et prêtes à être utilisées !")

from sklearn.datasets import load_iris, fetch_california_housing

# Chargement du dataset Iris pour la classification
iris = load_iris()
print("=== Dataset Iris Classification ===")
print("Nombre de samples - d'échantillons:", iris.data.shape[0])
print("Nombre de features - de caractéristiques:", iris.data.shape[1])
print("Classes à prédire:", iris.target_names)
print()

# Chargement du dataset California Housing pour la régression
housing = fetch_california_housing()
print("=== Dataset California Housing Regression ===")
print("Nombre de samples - d'échantillons:", housing.data.shape[0])
print("Nombre de features - de caractéristiques:", housing.data.shape[1])
print("Variable à prédire: Prix médian des maisons")

# Création d'un DataFrame pour mieux visualiser les données
df_iris = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df_iris['espèce'] = iris.target
print("\nAperçu du dataset Iris:")
print(df_iris.head())

# --- 4.1 : Statistiques descriptives ---
print("\n=== Statistiques descriptives pour le dataset Iris ===")
print(df_iris.describe())

# --- 4.2 : Vérification des données manquantes ---
print("\n=== Valeurs manquantes ===")
print("Nombre de valeurs manquantes par colonne:")
print(df_iris.isnull().sum())
print("Aucune valeur manquante détectée dans le dataset Iris.")

# --- 4.3 : Visualisation des données ---
print("\n=== Visualisation des données ===")

# Créer une figure avec plusieurs graphiques
fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(12, 10))
fig.suptitle('Visualisation des caractéristiques du dataset Iris', fontsize=16)

# Histogramme de la longueur des sépales
axes[0, 0].hist(df_iris['sepal length (cm)'], bins=20, color='skyblue', edgecolor='black')
axes[0, 0].set_title('Distribution de la longueur des sépales')
axes[0, 0].set_xlabel('Longueur des sépales (cm)')
axes[0, 0].set_ylabel('Fréquence')

# Nuage de points entre la longueur et la largeur des sépales
for espece in range(3):
    mask = df_iris['espèce'] == espece
    axes[0, 1].scatter(df_iris[mask]["sepal length (cm)"], 
                df_iris[mask]["sepal width (cm)"], 
                label=iris.target_names[espece],
                alpha=0.7)
axes[0, 1].set_title('Longueur vs Largeur des sépales')
axes[0, 1].set_xlabel('Longueur des sépales (cm)')
axes[0, 1].set_ylabel('Largeur des sépales (cm)')
axes[0, 1].legend()

# Boxplot pour détecter les outliers dans la longueur des pétales
axes[1,0].boxplot([df_iris[df_iris['espèce']==i]['petal length (cm)'] for i in range(3)], labels=iris.target_names)
axes[1,0].set_title('Boxplot de la longueur des pétales par espèce')
axes[1,0].set_ylabel('Longueur des pétales (cm)')

# Distribution des classes
axes[1,1].bar(iris.target_names, [sum(df_iris['espèce']==i) for i in range(3)], 
                                              color=['coral', 'lightgreen', 'lightskyblue'])
axes[1,1].set_title('Distribution des classes')
axes[1,1].set_ylabel('Nombre d\'échantillons par classe')

plt.tight_layout()
plt.show()

# --- 4.4 : Standardisation des données ---
from sklearn.preprocessing import StandardScaler

print("\n=== Standardisation des données ===")
print("""
La standardisation transforme les données pour avoir :
- Une moyenne de 0
- Un écart-type de 1

Formule : z = (x - moyenne) / écart-type

Pourquoi ? Certains algorithmes sont sensibles à l'échelle des données.
""")

# Exemple de standardisation
scaler = StandardScaler()
X_original = housing.data[:5, :2]  # Prenons juste 5 lignes et 2 colonnes
X_scaled = scaler.fit_transform(X_original)

print("Données AVANT standardisation:")
print(X_original)
print("\nDonnées APRÈS standardisation:")
print(X_scaled)
print("\nVérification - Moyenne des colonnes:", X_scaled.mean(axis=0))
print("Vérification - Écart-type des colonnes:", X_scaled.std(axis=0))

# --- 4.5 : Division Train/Test ---
from sklearn.model_selection import train_test_split

print("\n=== Division des données en ensembles d'entraînement et de test ===")
print("""
Principe fondamental du ML : 
- On ENTRAÎNE le modèle sur une partie des données (Train)
- On ÉVALUE le modèle sur des données qu'il n'a JAMAIS vues (Test)

Ratio typique : 80% train / 20% test
""")

# Division pour le dataset Iris
X_iris = iris.data
y_iris = iris.target

X_train_iris, X_test_iris, y_train_iris, y_test_iris = train_test_split(
    X_iris, y_iris, 
    test_size=0.2,      # 20% pour le test
    random_state=42,    # Pour la reproductibilité
    stratify=y_iris     # Garde la même proportion de classes
)

print(f"Taille du dataset complet: {len(X_iris)}")
print(f"Taille de l'ensemble d'entraînement: {len(X_train_iris)}")
print(f"Taille de l'ensemble de test: {len(X_test_iris)}")


