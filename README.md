# 2026A-PR02
Projet 2 de la session d'automne (INF1007)
Équipe: Bellegarde Maharlee et Anouf Kathy



## Description 
Cette application permter d'estimer la note qu'un film pourrait recevoir de la part du public avant même sa sortie. L'estimation est réalisé à l'aide d'un  modèle de forêt aléatoire entraîné sur un ensemble de données contenant des informations sur de nombreux films. L'utilisateur doit fournir cinq caractéristiques : le budget, la durée du film, l'année de sortie, la langue d'orgine et les genres. L'application affiche ensuite une note estimée sur 10 accompagnée d'une marge d'erreur. Elle compare également cette estimation avec les notes de films déjà connues afin de montrer où le film se situe dans leur distribution. Enfin, toutes les estimations effectuées sont enregistrées dans un historique consultable par l'utilisateur. 


## Données
Le jeu de données, TMDB 5000 Movies, a été téléchargé sur Kaggle( URL: https://www.kaggle.com/datasets/abdallahwagih/movies).
Licence indiqée sur la page: Unknown

Le fichier utilisé est `donnees/movies.csv`(4 803 films au départ) et les colonnes "cast", "crew" et "director" n'ont pas été considérées puisque ce sont des noms de personnes(voir "DECISIONS.md!)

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

Le modèle entraîné est déjà fourni dans `modeles.py`. Il n'est pas ré-entraîné à chaque lancement. 

## Fonctionnalitées de l'interface
Il y a un champ par caractéristique, adapté à son typre. Pour les caractéristiques budget, durée et année, ce sont des champs numérique. Pour la caractéristique de langue, on utilise une liste déroulante et de cases à cocher pour les genres.

On a fait plusieurs validation des saisies: un champs vide, non numérique ou hors intervalle affiche un message clair, sans plantage. 

Il y a le boutton «Prédire» qui permet de prédire la note sur 10 et de faire la conversion d'étoiles. Cela est accompagné avec une phrase d'explication. 

Le graphique intégré sur l'interface est la distribution des notes avec la position du film (voir figure/distribution_notes.png)

Pour l'historique, nous avons fait en sorte que chaque estimation est ajoutée à un fichier CSV, qui est consultable dans l'interface.


## Résultats

Problème : régression. Cible : vote_average.
Modèle : forêt aléatoire (scikit-learn), 80 % des films pour l'entraînement et 20 % pourle test, graine fixée (random_state=42).
Métrique : RMSE (erreur moyenne en points de note), avec le R² en complément. 
Résultats sur l'ensemble de test :


| | RMSE | R² |
|---|---|---|
| Référence (toujours la note moyenne) | 0.85 | 0 |
| Forêt aléatoire | 0.68 | 0.36 |

Le modèle présente cetaines limites. Il ne tient pas compte d'éléments importants comme le scénario, la qualité du jeu des acteurs, la réalisation, la campagne marketing ou les critiques. De plus, certaines variables ont été simplifiées, par exemple seules quelques langues sont considérées. Même si le modèle est meilleur que la référence, l'erreur typique demeure d'environ 0,68 point sur 10, ce qui signifie que les prédictions ne sont pas parfaitement exactes.

## Structure du code
```
2026A-PR02/
├── README.md, DECISIONS.md, JOURNAL_IA.md
├── requirements.txt, pytest.ini, .gitignore
├── .github/workflows/tests.yml   # lance pytest à chaque push
├── donnees/movies.csv            # jeu de données nettoyé
├── modeles/                      # modèle sauvegardé (joblib) et métadonnées (JSON)
├── src/
│   ├── donnees.py        # chargement, nettoyage, métadonnées
│   ├── exceptions.py     # DonneeInvalideError
│   ├── variables.py      # Variable (abstraite), VariableNumerique, VariableCategorielle, VariableMultiple
│   ├── modele.py         # encodage, classe Modele, entraînement, évaluation, RMSE (NumPy)
│   ├── entrainer.py      # script d'entraînement
│   ├── exploration.py    # graphique d'exploration
│   ├── theme.py          # couleurs et fabrique de widgets rétro
│   ├── icones.py         # icônes dessinées en pixels, étoiles
│   ├── interface.py      # classe Application (Tkinter)
│   └── main.py           # lancement de l'application 
└── tests/                # test_donnees.py, test_variables.py, test_modele.py, test_icones.py
```

Un choix de conception que nous avons fait est la construction des champs faite à partir des métadonnées JSON. Ainsi, l'interface s'adapte automatiquement aux caractéristiques du modèle (langues, genres, intervalles de valeurs) sans avoir à modifier son code.

## Outil du chapitre 7

Le décorateur @chronometrer (dans `modele.py`) mesure la durée de l'entraînement : il enveloppe la méthode `Modele.entrainer` et garde le temps écoulé dans un attribut, sans rien afficher.

## Tests et couverture

Il y a eu 55 tests pytest (cas usuels, cas limites, cas d'erreur avec pytest.raises, nombres à virgule avec pytest.approx).
La RMSE calculée avec NumPy est comparée à celle de scikit-learn dans un test.

Couverture mesurée avec `coverage` : 84 % (résultat de `coverage report`).


## Documentation consultée

- pandas, « 10 minutes to pandas » : https://pandas.pydata.org/docs/user_guide/10min.html
- scikit-learn, `RandomForestRegressor` :
  https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestRegressor.html
- Python, module tkinter : https://docs.python.org/3/library/tkinter.html
- pytest : https://docs.pytest.org

