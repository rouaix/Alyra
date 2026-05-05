# 🖼️ Analyseur d'Images - EDA (Exploratory Data Analysis)

Une application Streamlit moderne et complète pour l'analyse exploratoire de données d'images. Cette application permet de comprendre la distribution, les caractéristiques et les propriétés fondamentales d'un ensemble d'images.

## ✨ Fonctionnalités Principales

### 📈 Vue d'Ensemble
- **Métriques globales** : Nombre d'images, pixels totaux, taille moyenne, formats
- **Visualisations** : Distribution des dimensions, répartition des formats
- **Statistiques descriptives** : Ratios d'aspect, comparaisons de tailles

### 🎨 Analyse Colorimétrique
- **Histogrammes RGB** : Distribution des couleurs par canal
- **Couleurs dominantes** : Extraction automatique avec K-means clustering
- **Métriques colorimétriques** : Luminosité, saturation, teinte
- **Comparaisons inter-images** : Visualisations 2D et 3D dans l'espace colorimétrique

### 🔍 Analyse de Qualité & Texture
- **Netteté** : Mesure de la netteté via variance du Laplacien
- **Contraste** : Calcul de l'écart-type des niveaux de gris
- **Détection de contours** : Densité des contours avec Canny
- **Complexité de texture** : Analyse d'entropie locale
- **Profils comparatifs** : Radar charts pour comparer les métriques

### 🖼️ Galerie Interactive
- **Filtrage avancé** : Par dimensions, format, et autres critères
- **Affichage personnalisable** : Nombre d'images par ligne ajustable
- **Informations rapides** : Métadonnées essentielles sous chaque image

### 📋 Rapport Détaillé
- **Résumé exécutif** : Statistiques globales du dataset
- **Tableau complet** : Toutes les métriques dans un DataFrame
- **Export CSV** : Téléchargement du rapport d'analyse
- **Insights automatiques** : Détection de problèmes potentiels

## 🚀 Installation

### Prérequis
- Python 3.8 ou plus récent
- pip (gestionnaire de paquets Python)

### Installation des dépendances
```bash
pip install -r requirements.txt
```

### Lancement de l'application
```bash
streamlit run app.py
```

L'application s'ouvrira automatiquement dans votre navigateur à l'adresse `http://localhost:8501`

## 🎯 Utilisation

### 1. Chargement des Images
- Utilisez la barre latérale pour sélectionner vos images
- Formats supportés : PNG, JPG, JPEG, GIF, BMP, TIFF
- Sélection multiple possible
- Cliquez sur "Analyser les Images" pour démarrer le traitement

### 2. Navigation dans l'Interface
L'application est organisée en 5 onglets principaux :

#### 📈 Vue d'Ensemble
- Découvrez les caractéristiques générales de votre dataset
- Visualisez la distribution des dimensions et formats
- Obtenez des métriques clés instantanément

#### 🎨 Analyse Colorimétrique
- Sélectionnez une image pour une analyse détaillée
- Explorez les couleurs dominantes et histogrammes
- Comparez les propriétés colorimétriques entre images

#### 🔍 Qualité & Texture
- Analysez la netteté, le contraste et la complexité
- Comparez les profils de qualité avec des radar charts
- Identifiez les corrélations entre métriques

#### 🖼️ Galerie Interactive
- Filtrez vos images selon différents critères
- Personnalisez l'affichage selon vos préférences
- Accédez rapidement aux informations essentielles

#### 📋 Rapport Détaillé
- Consultez le résumé exécutif complet
- Explorez le tableau de données détaillé
- Téléchargez votre rapport d'analyse
- Découvrez les insights automatiques

## 🔧 Architecture Technique

### Technologies Utilisées
- **Streamlit** : Interface web interactive
- **OpenCV** : Traitement d'images avancé
- **Pillow (PIL)** : Manipulation d'images
- **NumPy** : Calculs numériques
- **Pandas** : Manipulation de données
- **Plotly** : Visualisations interactives
- **Scikit-image** : Algorithmes d'analyse d'images
- **Scikit-learn** : Clustering des couleurs dominantes

### Métriques Calculées

#### Informations de Base
- Dimensions (largeur × hauteur)
- Format et mode colorimétrique
- Taille en bytes
- Ratio d'aspect
- Nombre total de pixels

#### Analyse Colorimétrique
- Histogrammes RGB
- Conversion HSV (Teinte, Saturation, Valeur)
- Moyennes et écarts-types par canal
- 5 couleurs dominantes (K-means)
- Luminosité globale

#### Métriques de Qualité
- **Netteté** : Variance du filtre Laplacien
- **Contraste** : Écart-type des niveaux de gris
- **Densité des contours** : Ratio pixels de contour/total
- **Complexité de texture** : Entropie locale moyenne
- **Gamme dynamique** : Différence max-min intensité

## 📊 Cas d'Usage

### 🔬 Recherche & Développement
- Analyse de datasets d'images pour ML/DL
- Contrôle qualité de collections d'images
- Préparation de données pour l'entraînement

### 📷 Photographie & Médias
- Analyse de portfolios photographiques
- Contrôle de cohérence visuelle
- Optimisation de collections d'images

### 🏭 Industrie & Production
- Contrôle qualité en production
- Analyse de données visuelles industrielles
- Standardisation de ressources graphiques

### 🎓 Éducation & Formation
- Apprentissage de l'analyse d'images
- Démonstrations pédagogiques
- Projets étudiants en vision par ordinateur

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. Forkez le projet
2. Créez une branche pour votre fonctionnalité
3. Committez vos changements
4. Poussez vers la branche
5. Ouvrez une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 🆘 Support

Pour toute question ou problème :
- Ouvrez une issue sur GitHub
- Consultez la documentation Streamlit
- Vérifiez les dépendances et versions

## 🔄 Mises à Jour Futures

### Fonctionnalités Prévues
- [ ] Détection d'objets avec YOLO
- [ ] Analyse de similarité entre images
- [ ] Export de rapports PDF
- [ ] Intégration base de données
- [ ] API REST pour analyse batch
- [ ] Support formats vidéo
- [ ] Analyse de métadonnées EXIF étendues

---

**Développé avec ❤️ pour la communauté d'analyse de données visuelles** 