# 2026A-PR02
Projet 2 de la session d'automne (INF1007)
Équipe: Bellegarde Maharlee et Anouf Kathy



## Description 
Cette application permter d'estimer la note qu'un film pourrait recevoir de la part du public avant même sa sortie. L'estimation est réalisé à l'aide d'un  modèle de forêt aléatoire entraîné sur un ensemble de données contenant des informations sur de nombreux films. L'utilisateur doit fournir cinq caractéristiques : le budget, la durée du film, l'année de sortie, la langue d'orgine et les genres. L'application affiche ensuite une note estimée sur 10 accompagnée d'une marge d'erreur. Elle compare également cette estimation avec les notes de films déjà connues afin de montrer où le film se situe dans leur distribution. Enfin, toutes les estimations effectuées sont enregistrées dans un historique consultable par l'utilisateur. 


## Données
Le jeu de données, TMDB 5000 Movies, a été téléchargé sur Kaggle( URL: https://www.kaggle.com/datasets/abdallahwagih/movies).
Licence indiqée sur la page: Unknown

Le fichier utilisé est "donnees/movies.csv"(4 803 films au départ) et les colonnes "cast", "crew" et "director" n'ont pas été considérées puisque ce sont des noms de personnes(voir "DECISIONS.md!)

## Installation
Il faut Python 3.10 ou plus et Git. Tkinter est inclus avec Python. Il faut s'assurer que les bibliothèques dans "requirements.txt" sont installées.

```bash
git clone https://github.com/LeeDo6565/2026A-PR02.git
cd 2026A-PR02
python -m venv .venv
.venv\Scripts\activate          # Windows (source .venv/bin/activate sous Mac et Linux)
pip install -r requirements.txt
```
## Lancement
```bash
python src/main.py              # ouvre l'application
python src/entrainer.py         # ré-entraîne le modèle et affiche les scores (facultatif)
pytest                          # lance les tests
coverage run -m pytest          # mesure la couverture
coverage report -m              # affiche le résultat
```

Le modéle entraîné est déjà fourni dans "modeles". Il n'est pas ré-entraîné à chaque lancement. 

## Fonctionnalitées de l'interface









