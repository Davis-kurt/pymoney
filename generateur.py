"""Générateur de fausses transactions pour tester et analyser PyMoney."""

import random
from datetime import datetime, timedelta

from config import CHEMIN_COMPTES, MONTANT_MIN
from operations import afficher_historique, calculer_frais_retrait, calculer_frais_transfert

TYPES = ["depot", "retrait", "transfert"]
POIDS = [50, 35, 15]
MONTANT_MAX = 100_000
REFERENCE_GRAINE = datetime(2026, 9, 21, 12, 0, 0)


def date_aleatoire(jours, reference=None):
    """Renvoie une date ISO aléatoire dans les `jours` derniers jours."""
    reference = reference or datetime.now()
    secondes = random.randint(0, jours * 24 * 3600)
    return (reference - timedelta(seconds=secondes)).isoformat(timespec="seconds")


def generer_transactions(comptes, n, jours=30, graine=None):
    """Ajoute n transactions aléatoires aux historiques des comptes."""
    if graine is not None:
        random.seed(graine)
        reference = REFERENCE_GRAINE
    else:
        reference = datetime.now()

    numeros = list(comptes)

    for _ in range(n):
        numero = random.choice(numeros)
        compte = comptes[numero]
        type_op = random.choices(TYPES, weights=POIDS, k=1)[0]
        montant = random.randint(MONTANT_MIN, MONTANT_MAX)
        montant = montant // 100 * 100

        frais = 0
        contrepartie = None
        if type_op == "retrait":
            frais = calculer_frais_retrait(montant)
        elif type_op == "transfert":
            frais = calculer_frais_transfert(montant)
            destinataires = [candidat for candidat in numeros if candidat != numero]
            if destinataires:
                contrepartie = random.choice(destinataires)

        compte["historique"].append(
            {
                "date": date_aleatoire(jours, reference),
                "type": type_op,
                "montant": montant,
                "frais": frais,
                "contrepartie": contrepartie,
            }
        )

    for compte in comptes.values():
        compte["historique"].sort(key=lambda transaction: transaction["date"])


if __name__ == "__main__":
    from stockage import charger_comptes, sauvegarder_comptes

    comptes = charger_comptes(CHEMIN_COMPTES)
    generer_transactions(comptes, 20)
    sauvegarder_comptes(comptes, CHEMIN_COMPTES)
    for numero, compte in comptes.items():
        print(f"\n=== {compte['titulaire']} ({numero}) ===")
        afficher_historique(compte)
