"""Rapport opérateur PyMoney."""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from analyse import charger_transactions
from config import CHEMIN_TRANSACTIONS
from fraude import (
    REGLES,
    comptes_a_surveiller,
    regle_inhabituel,
    regle_nuit,
    regle_rafale,
)
from operations import formater_montant

DOSSIER = "rapport"
TOP_COMPTES = 5
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


def masquer(numero):
    """Masque le milieu d'un numéro de compte."""
    return numero[:2] + "****" + numero[-4:]


def afficher_activite(df):
    """Affiche la période, le nombre de transactions et le volume."""
    print("--- 1. Activité ---")
    print(f"Période : {df['date'].min():%d/%m/%Y} au {df['date'].max():%d/%m/%Y}")
    print(f"Transactions : {len(df)}")
    print(f"Volume total : {formater_montant(int(df['montant'].sum()))}")
    print(f"Montant médian : {formater_montant(int(df['montant'].median()))}")


def afficher_revenus(df):
    """Affiche les frais perçus au total et par type."""
    print("--- 2. Revenus ---")
    print(f"Frais perçus : {formater_montant(int(df['frais'].sum()))}")
    for type_op, montant in df.groupby("type")["frais"].sum().sort_values(ascending=False).items():
        print(f"  {type_op} : {formater_montant(int(montant))}")


def afficher_usage(df):
    """Affiche l'heure de pointe et le jour le plus actif."""
    print("--- 3. Usage ---")
    heure = int(df["heure"].mode().iloc[0])
    jour = df["date"].dt.day_of_week.map(dict(enumerate(JOURS))).value_counts().idxmax()
    print(f"Heure de pointe : {heure} h")
    print(f"Jour le plus actif : {jour}")


def afficher_top_comptes(df):
    """Affiche les comptes les plus actifs avec un numéro masqué."""
    print("--- 4. Top comptes ---")
    top = (
        df.groupby(["numero", "titulaire"])
        .agg(operations=("montant", "count"), volume=("montant", "sum"))
        .reset_index()
        .nlargest(TOP_COMPTES, "volume")
    )
    for _, compte in top.iterrows():
        print(
            f"  {masquer(compte['numero'])} {compte['titulaire']} : "
            f"{int(compte['operations'])} opérations, "
            f"{formater_montant(int(compte['volume']))}"
        )


def afficher_alertes(df):
    """Affiche les comptes à surveiller et le détail des règles."""
    print("--- 5. Alertes ---")
    surveillance = comptes_a_surveiller(df)
    if surveillance.empty:
        print("Aucun compte à surveiller")
        return
    for _, compte in surveillance.iterrows():
        print(
            f"  {masquer(compte['numero'])} {compte['titulaire']} : "
            f"{int(compte['alertes'])} alertes "
            f"(nuit {int(compte['nuit'])}, rafale {int(compte['rafale'])}, "
            f"inhabituel {int(compte['inhabituel'])})"
        )


def exporter_alertes(df):
    """Écrit les transactions en alerte dans rapport/alertes.csv."""
    alertes = df[df["nb_alertes"] > 0].copy()
    alertes["numero"] = alertes["numero"].map(masquer)
    colonnes = [
        "date",
        "numero",
        "titulaire",
        "type",
        "montant",
        "frais",
        "contrepartie",
        "nb_alertes",
        "alerte_nuit",
        "alerte_rafale",
        "alerte_inhabituel",
    ]
    chemin = os.path.join(DOSSIER, "alertes.csv")
    alertes[colonnes].to_csv(chemin, index=False)
    print(f"{len(alertes)} transaction(s) en alerte exportée(s) vers {chemin}")


def enregistrer(serie, nom, **options):
    """Enregistre un graphique dans le dossier du rapport."""
    graphique = serie.plot(**options)
    figure = graphique.get_figure()
    figure.savefig(os.path.join(DOSSIER, nom), dpi=150, bbox_inches="tight")
    plt.close(figure)


def graphiques(df):
    """Produit trois graphiques dans rapport/."""
    par_jour = df.groupby(df["date"].dt.date)["montant"].sum() / 1_000
    enregistrer(
        par_jour,
        "volume_journalier.png",
        figsize=(8, 3),
        title="Volume quotidien",
        xlabel="",
        ylabel="Milliers de FCFA",
    )

    frais = df.groupby("type")["frais"].sum().sort_values()
    enregistrer(
        frais,
        "frais_par_type.png",
        kind="barh",
        figsize=(6, 3),
        title="Frais par type d'opération",
        xlabel="FCFA",
    )

    retraits = df[df["type"] == "retrait"]
    couleurs = retraits["nb_alertes"].gt(0).map({True: "crimson", False: "steelblue"})
    graphique = retraits.plot(
        kind="scatter",
        x="heure",
        y="montant",
        c=couleurs,
        s=40,
        figsize=(8, 4),
        title="Retraits par heure (alertes en rouge)",
        xlabel="Heure",
        ylabel="Montant (FCFA)",
    )
    figure = graphique.get_figure()
    figure.savefig(
        os.path.join(DOSSIER, "retraits_alertes.png"), dpi=150, bbox_inches="tight"
    )
    plt.close(figure)


def main():
    """Charge les transactions et produit le rapport complet."""
    df = charger_transactions(CHEMIN_TRANSACTIONS)
    df = regle_nuit(df)
    df = regle_rafale(df)
    df = regle_inhabituel(df)
    df["nb_alertes"] = df[REGLES].sum(axis=1)

    os.makedirs(DOSSIER, exist_ok=True)
    afficher_activite(df)
    afficher_revenus(df)
    afficher_usage(df)
    afficher_top_comptes(df)
    afficher_alertes(df)
    exporter_alertes(df)
    graphiques(df)


if __name__ == "__main__":
    main()
