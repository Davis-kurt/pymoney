"""Analyse des transactions PyMoney."""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from config import CHEMIN_TRANSACTIONS
from operations import formater_montant

TYPES_VALIDES = {"depot", "retrait", "transfert", "paiement"}
GRILLE_BORNES = [0, 5_000, 20_000, 100_000, float("inf")]
GRILLE_FRAIS = [50, 150, 400, 1_000]


def charger_transactions(chemin):
    """Charge et nettoie un export CSV de PyMoney."""
    df = pd.read_csv(chemin, dtype={"numero": str, "contrepartie": str})
    if df.empty:
        df["heure"] = pd.Series(dtype=int)
        return df

    df = df.drop_duplicates()
    df["type"] = df["type"].str.strip().str.lower()
    df = df[df["type"].isin(TYPES_VALIDES)].copy()
    df["montant"] = pd.to_numeric(
        df["montant"].astype(str).str.replace(" ", ""), errors="coerce"
    )
    df = df[df["montant"] >= 100].copy()

    grille = pd.cut(df["montant"], bins=GRILLE_BORNES, labels=GRILLE_FRAIS).astype(int)
    attendus = grille.where(df["type"] == "retrait", 0)
    attendus = (df["montant"] // 100).where(df["type"] == "transfert", attendus)

    df["frais"] = pd.to_numeric(df["frais"], errors="coerce")
    df["frais"] = df["frais"].fillna(attendus)

    annuaire = (
        df.dropna(subset=["titulaire"])
        .drop_duplicates("numero")
        .set_index("numero")["titulaire"]
    )
    df["titulaire"] = df["titulaire"].fillna(df["numero"].map(annuaire))

    df["date"] = pd.to_datetime(df["date"])
    df["montant"] = df["montant"].astype(int)
    df["frais"] = df["frais"].astype(int)
    df["heure"] = df["date"].dt.hour
    return df.sort_values(["numero", "date"]).reset_index(drop=True)


def statistiques_globales(df):
    """Indicateurs clés de toute l'activité."""
    if df.empty:
        return {
            "operations": 0,
            "volume": 0,
            "frais": 0,
            "montant_median": 0,
            "heure_pointe": None,
        }
    return {
        "operations": len(df),
        "volume": int(df["montant"].sum()),
        "frais": int(df["frais"].sum()),
        "montant_median": int(df["montant"].median()),
        "heure_pointe": int(df["heure"].mode().iloc[0]),
    }


def statistiques_compte(df, numero):
    """Indicateurs clés d'un compte. Lève ValueError si le compte n'a aucune transaction."""
    transactions = df[df["numero"] == numero]
    if transactions.empty:
        raise ValueError(f"Aucune transaction pour le compte {numero}")
    return {
        "operations": len(transactions),
        "volume": int(transactions["montant"].sum()),
        "frais": int(transactions["frais"].sum()),
        "montant_median": int(transactions["montant"].median()),
        "heure_pointe": int(transactions["heure"].mode().iloc[0]),
        "repartition": transactions["type"].value_counts().to_dict(),
    }


def afficher_statistiques(stats, titre="Statistiques"):
    """Affiche les statistiques dans la console."""
    print(f"--- {titre} ---")
    print(f"Opérations : {stats['operations']}")
    print(f"Volume : {formater_montant(stats['volume'])}")
    print(f"Frais : {formater_montant(stats['frais'])}")
    print(f"Montant médian : {formater_montant(stats['montant_median'])}")
    print(f"Heure de pointe : {stats['heure_pointe']} h")
    if "repartition" in stats:
        print("Répartition par type :")
        for type_op, nombre in stats["repartition"].items():
            print(f"  {type_op} : {nombre}")


def _enregistrer(serie, chemin, **options):
    graphique = serie.plot(**options)
    figure = graphique.get_figure()
    figure.savefig(chemin, dpi=150, bbox_inches="tight")
    plt.close(figure)


def graphiques(df, dossier="graphiques"):
    """Enregistre les graphiques d'analyse en PNG. Renvoie la liste des chemins."""
    if df.empty:
        return []

    os.makedirs(dossier, exist_ok=True)
    fichiers = []

    par_jour = df.groupby(df["date"].dt.date)["montant"].sum() / 1_000_000
    chemin = os.path.join(dossier, "volume_journalier.png")
    _enregistrer(
        par_jour,
        chemin,
        figsize=(10, 4),
        title="Volume quotidien des transactions",
        xlabel="",
        ylabel="Millions de FCFA",
    )
    fichiers.append(chemin)

    frais_type = df.groupby("type")["frais"].sum().sort_values()
    chemin = os.path.join(dossier, "frais_par_type.png")
    _enregistrer(
        frais_type,
        chemin,
        kind="barh",
        figsize=(8, 3.5),
        title="Frais perçus par type d'opération",
        xlabel="FCFA",
    )
    fichiers.append(chemin)

    chemin = os.path.join(dossier, "distribution_montants.png")
    _enregistrer(
        df["montant"],
        chemin,
        kind="hist",
        bins=50,
        figsize=(8, 4),
        title="Distribution des montants",
        xlabel="Montant (FCFA)",
    )
    fichiers.append(chemin)

    activite = df.groupby("heure").size()
    chemin = os.path.join(dossier, "activite_horaire.png")
    _enregistrer(
        activite,
        chemin,
        kind="bar",
        figsize=(10, 3.5),
        title="Nombre de transactions par heure",
        xlabel="Heure",
        ylabel="Transactions",
    )
    fichiers.append(chemin)

    return fichiers


if __name__ == "__main__":
    if not os.path.exists(CHEMIN_TRANSACTIONS):
        print(f"Fichier introuvable : {CHEMIN_TRANSACTIONS}")
        print("Exportez les transactions avec le menu 6 ou placez le fichier du cours.")
        raise SystemExit(1)

    df = charger_transactions(CHEMIN_TRANSACTIONS)
    print(f"{len(df)} transaction(s) après nettoyage")
    afficher_statistiques(statistiques_globales(df), "Statistiques globales")
    fichiers = graphiques(df)
    print("Graphiques enregistrés :")
    for fichier in fichiers:
        print(f"  {fichier}")
