
import logging
import time
from pathlib import Path
from decimal import Decimal

from scraper.requests_handler import (
    creer_session,
    telecharger_page
)

from scraper.parser import extraire_livres

from scraper.pagination import trouver_page_suivante

from scraper.exporter import exporter_csv


# Configuration du projet
URL_DEPART = "https://books.toscrape.com/"

DOSSIER_PROJET = Path(__file__).resolve().parent

DOSSIER_LOGS = DOSSIER_PROJET / "logs"

DOSSIER_DATA = DOSSIER_PROJET / "data"

FICHIER_CSV = DOSSIER_DATA / "livres.csv"


def configurer_logs():
    """
    Configure l'enregistrement des événements.
    """

    DOSSIER_LOGS.mkdir(exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(
                DOSSIER_LOGS / "scraper.log",
                encoding="utf-8"
            ),
            logging.StreamHandler()
        ]
    )


def trouver_livre_moins_cher(livres):
    """
    Identifie le livre ayant le prix le plus bas.
    """

    if not livres:
        return None

    return min(
        livres,
        key=lambda livre: Decimal(livre["prix"])
    )


def lancer_scraping():
    """
    Fonction principale du projet.
    """

    configurer_logs()

    logging.info("Démarrage du scraping.")

    session = creer_session()

    url_actuelle = URL_DEPART

    tous_les_livres = []

    urls_deja_vues = set()

    nombre_pages = 0

    nombre_erreurs = 0

    try:

        while url_actuelle:

            if url_actuelle in urls_deja_vues:
                logging.warning(
                    "Page déjà visitée : %s",
                    url_actuelle
                )
                break

            urls_deja_vues.add(url_actuelle)

            logging.info(
                "Téléchargement de : %s",
                url_actuelle
            )

            try:

                html = telecharger_page(
                    session,
                    url_actuelle
                )

                nombre_pages += 1

                livres_page = extraire_livres(
                    html,
                    url_actuelle
                )

                tous_les_livres.extend(livres_page)

                logging.info(
                    "%s livre(s) récupéré(s) sur cette page.",
                    len(livres_page)
                )

                url_actuelle = trouver_page_suivante(
                    html,
                    url_actuelle
                )

                time.sleep(1)

            except Exception as erreur:

                nombre_erreurs += 1

                logging.exception(
                    "Erreur pendant le traitement de la page : %s",
                    erreur
                )

                break

    finally:

        session.close()

    # Suppression des doublons par URL
    livres_uniques = {
        livre["url"]: livre
        for livre in tous_les_livres
    }

    livres_final = list(livres_uniques.values())

    nombre_doublons = (
        len(tous_les_livres) - len(livres_final)
    )

    # Exportation de toutes les données
    if livres_final:

        exporter_csv(
            livres_final,
            FICHIER_CSV
        )

        logging.info(
            "Fichier CSV créé : %s",
            FICHIER_CSV
        )

    # Analyse du prix
    livre_moins_cher = trouver_livre_moins_cher(
        livres_final
    )

    # Rapport final
    print("\n" + "=" * 45)

    print("       RAPPORT FINAL DU SCRAPING")

    print("=" * 45)

    print(f"Pages parcourues : {nombre_pages}")

    print(f"Livres récupérés : {len(tous_les_livres)}")

    print(f"Livres uniques : {len(livres_final)}")

    print(f"Doublons : {nombre_doublons}")

    print(f"Erreurs : {nombre_erreurs}")

    if livre_moins_cher:

        print("\nLIVRE LE MOINS CHER")

        print(f"Titre : {livre_moins_cher['titre']}")

        print(f"Prix : £{livre_moins_cher['prix']}")

    else:

        print("\nAucun livre n'a été récupéré.")

    print(f"\nFichier CSV : {FICHIER_CSV}")

    print("=" * 45)


if __name__ == "__main__":

    lancer_scraping()

