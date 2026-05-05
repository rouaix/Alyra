# Interface DuckDB-Gradio pour les données SIRENE

Cette application permet d'exécuter des requêtes SQL sur les données SIRENE géolocalisées via une interface web Gradio, en chargeant directement les données depuis le fichier Parquet en ligne.

## 🚀 Fonctionnalités

- **Interface web simple et intuitive** avec Gradio
- **Requêtage SQL direct** sur les données Parquet en ligne
- **Chargement automatique** des données depuis l'URL
- **Exemples de requêtes** prédéfinis
- **Affichage des résultats** sous forme de DataFrame interactif
- **Schéma de données** consultable
- **Aucune installation locale** requise

## 📋 Prérequis

- Python 3.8 ou supérieur
- Connexion internet (pour accéder aux données SIRENE)

## 🛠️ Installation

1. **Cloner ou télécharger le projet**
   ```bash
   git clone <url-du-repo>
   cd duckdb-gradio
   ```

2. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

3. **Lancer l'application** ⚡
   ```bash
   python app.py
   ```

4. **Accéder à l'interface**
   - Ouvrez votre navigateur
   - Allez à l'adresse : `http://localhost:7860`

## 🚀 Utilisation

1. **Exécuter des requêtes**
   - Entrez votre requête SQL dans la zone de texte
   - Cliquez sur "Exécuter"
   - Consultez les résultats dans le tableau

2. **Consulter le schéma**
   - Cliquez sur "Afficher le schéma" pour voir la structure des données et les colonnes disponibles

3. **Utiliser les exemples**
   - Cliquez sur les boutons "Exemple 1", "Exemple 2", etc. pour charger des requêtes prédéfinies

### 🎯 Interface Simplifiée

L'application propose une **interface unique et simple** :

- **Zone de requête SQL** : Saisissez vos requêtes directement
- **Boutons d'action** : Exécuter, Effacer, Afficher le schéma
- **Exemples prédéfinis** : Requêtes d'exemple en un clic
- **Résultats interactifs** : Tableau avec les données retournées
- **Aide intégrée** : Schéma complet et liste des colonnes disponibles

## 📊 Exemples de requêtes

> **⚠️ Important :** Les données SIRENE utilisent des noms de colonnes en camelCase (ex: `codeCommuneEtablissement`). Utilisez le bouton "Afficher le schéma" pour voir tous les noms disponibles.

### Requêtes de base
```sql
-- Afficher les 10 premiers enregistrements
SELECT * FROM sirene LIMIT 10

-- Compter le nombre total d'entreprises
SELECT COUNT(*) as total_entreprises FROM sirene
```

### Requêtes par commune
```sql
-- Top 10 des communes avec le plus d'entreprises
SELECT codeCommuneEtablissement, COUNT(*) as nb_entreprises 
FROM sirene 
GROUP BY codeCommuneEtablissement 
ORDER BY nb_entreprises DESC 
LIMIT 10

-- Entreprises d'une commune spécifique (ex: Paris 1er)
SELECT * FROM sirene 
WHERE codeCommuneEtablissement = '75001' 
LIMIT 5
```

### Requêtes géographiques
```sql
-- Communes parisiennes
SELECT DISTINCT codeCommuneEtablissement 
FROM sirene 
WHERE codeCommuneEtablissement LIKE '75%' 
ORDER BY codeCommuneEtablissement
```

## 🔧 Configuration

Les paramètres de l'application sont configurables dans `config.py` :

- **URL des données** : `SIRENE_URL`
- **Configuration Gradio** : `GRADIO_CONFIG`
- **Configuration DuckDB** : `DUCKDB_CONFIG`
- **Exemples de requêtes** : `EXAMPLE_QUERIES`

## 📁 Structure du projet

```
duckdb-gradio/
├── app.py              # Application principale Gradio
├── config.py           # Configuration de l'application
├── requirements.txt    # Dépendances Python
└── README.md          # Documentation
```

## ⚡ Avantages de l'approche directe

- **Simplicité maximale** : Aucune configuration requise
- **Données toujours à jour** : Lecture directe depuis la source officielle
- **Aucun stockage local** : Pas de fichiers à gérer
- **Démarrage instantané** : L'application est prête immédiatement
- **Facilité de déploiement** : Fonctionne partout avec une connexion internet

## 🔒 Sécurité

- Seules les requêtes `SELECT` sont autorisées
- Validation basique des requêtes SQL
- Pas d'exécution de requêtes destructives

## 🐛 Dépannage

### Erreur de connexion aux données
- Vérifiez votre connexion internet
- L'URL des données SIRENE est-elle accessible ?

### Erreur de mémoire
- Ajustez `memory_limit` dans `config.py`
- Fermez d'autres applications pour libérer de la RAM

### Port déjà utilisé
- Modifiez `server_port` dans `config.py`
- Ou arrêtez l'application utilisant le port 7860

### Performance lente
- Les requêtes peuvent être lentes selon votre connexion internet
- Les données sont chargées à chaque requête depuis l'URL

## 📚 Ressources

- [Documentation Gradio](https://www.gradio.app/docs/)
- [Documentation DuckDB](https://duckdb.org/docs/)
- [Données SIRENE](https://www.data.gouv.fr/fr/datasets/sirene/)

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer des améliorations
- Ajouter de nouveaux exemples de requêtes

## 📄 Licence

Ce projet est sous licence MIT.
