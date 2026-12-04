"""Configuration de PyMoney."""

CHEMIN_COMPTES = "comptes.json"
CHEMIN_EXPORT = "demo_export.csv"
CHEMIN_TRANSACTIONS = "transactions.csv"

MONTANT_MIN = 100
SOLDE_MAX = 2_000_000
PLAFOND_JOUR = 1_000_000
TAUX_TRANSFERT = 1

GRILLE_RETRAIT = [
    (5_000, 50),
    (20_000, 150),
    (100_000, 400),
    (500_000, 1_000),
]
