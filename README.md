
# Books Scraper

## Présentation

Books Scraper est une application Python de Web Scraping
qui collecte automatiquement les informations du catalogue
Books to Scrape je me suis basé sur le peu de notion que j'avais sur la question et me suis construis un cours intensive d'une semaine sur ChatGPT qui est d'ailleurs la base de se script.

## Fonctionnalités

- Extraction des titres des livres.
- Récupération des prix.
- Récupération de la disponibilité.
- Extraction des notes.
- Récupération des URL.
- Pagination automatique.
- Suppression des doublons.
- Exportation CSV.
- Identification du livre le moins cher.

## Technologies

- Python 3
- Requests
- BeautifulSoup4
- CSV
- Logging

## Installation

Créer un environnement virtuel :

```bash
python -m venv .venv
```

Activer l'environnement sous Windows :

```powershell
.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```bash
python -m pip install -r requirements.txt
```

## Exécution

```bash
python main.py
```

## Résultats

Les données collectées sont enregistrées dans :

`data/livres.csv`

Les journaux sont enregistrés dans :

`logs/scraper.log`

## Site cible

https://books.toscrape.com/
