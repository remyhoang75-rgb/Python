# Python Exercises 🐍

Un petit repository pour s'entraîner en Python et **montrer son niveau** lors d'entretiens.

## Structure
```
.
├─ src/exercises/          # tes solutions
├─ tests/                  # tests unitaires (pytest)
├─ notebooks/              # notebooks Jupyter
├─ .github/workflows/ci.yml# CI: lint + tests
├─ pyproject.toml          # config outils (ruff, black, pytest)
├─ .pre-commit-config.yaml # hooks automatiques
└─ README.md
```

## Démarrage rapide
```bash
# créer et activer un venv (exemple)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

pip install -r requirements.txt
pre-commit install
pytest -q
```

## Exercices suggérés
- **Bases**: chaînes, listes, dicts, boucles, compréhension de listes
- **Algo**: FizzBuzz, anagrammes, nombres premiers, recherche binaire
- **Fichiers**: CSV/JSON, parsing log
- **OO**: classes, dataclasses
- **Web**: mini API FastAPI (bonus)
- **Data**: pandas – nettoyage simple (bonus)

> Chaque exercice a un fichier dans `src/exercises/` et un test associé dans `tests/`.

## Comment exécuter les tests
```bash
pytest -q
```

## Qualité de code
- **ruff** (lint)  
- **black** (formatage)  
- **pre-commit** (vérifications locales)  

Le CI GitHub Actions exécute lint + tests à chaque *push* et affiche un badge.

## Partager par e‑mail
- Lien du repo GitHub
- 1–2 phrases sur l'objectif
- Liste rapide des sujets couverts
- Capture d'écran du statut **CI: passing**

Bonne pratique: ajouter un court `README` dans chaque dossier d'exercice expliquant l'approche.
