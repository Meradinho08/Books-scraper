
import csv
from pathlib import Path


def exporter_csv(livres, chemin_fichier):
    """
    Enregistre tous les livres dans un fichier CSV.
    """

    chemin = Path(chemin_fichier)

    chemin.parent.mkdir(parents=True, exist_ok=True)

    colonnes = [
        "titre",
        "prix",
        "disponibilite",
        "note",
        "url"
    ]

    with chemin.open(
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as fichier:

        writer = csv.DictWriter(
            fichier,
            fieldnames=colonnes
        )

        writer.writeheader()

        writer.writerows(livres)

    return chemin
