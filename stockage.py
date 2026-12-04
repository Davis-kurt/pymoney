"""Persistance des données PyMoney."""

import copy
import csv
import json
import os

from donnees import comptes as COMPTES_DEPART

COLONNES_CSV = ["date", "numero", "titulaire", "type", "montant", "frais", "contrepartie"]


def charger_comptes(chemin):
    """Charge les comptes depuis un fichier JSON.

    Fichier absent : renvoie une copie des comptes de départ.
    Fichier corrompu : le renomme en .bak et renvoie les comptes de départ.
    """
    if not os.path.exists(chemin):
        return copy.deepcopy(COMPTES_DEPART)

    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except (json.JSONDecodeError, OSError) as erreur:
        print(f"⚠️ Fichier de comptes illisible : {erreur}")
        sauvegarde = chemin + ".bak"
        try:
            os.replace(chemin, sauvegarde)
            print(f"Le fichier a été renommé en {sauvegarde}.")
        except OSError:
            print(f"Impossible de renommer {chemin}.")
        return copy.deepcopy(COMPTES_DEPART)


def sauvegarder_comptes(comptes, chemin):
    """Sauvegarde les comptes dans un fichier JSON."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(comptes, fichier, ensure_ascii=False, indent=2)


def exporter_csv(comptes, chemin):
    """Exporte toutes les transactions de tous les comptes dans un CSV.

    Renvoie le nombre de transactions exportées.
    """
    nombre = 0
    with open(chemin, "w", encoding="utf-8", newline="") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=COLONNES_CSV)
        writer.writeheader()
        for numero, compte in comptes.items():
            for transaction in compte["historique"]:
                writer.writerow(
                    {
                        "date": transaction["date"],
                        "numero": numero,
                        "titulaire": compte["titulaire"],
                        "type": transaction["type"],
                        "montant": transaction["montant"],
                        "frais": transaction["frais"],
                        "contrepartie": transaction["contrepartie"],
                    }
                )
                nombre += 1
    return nombre
