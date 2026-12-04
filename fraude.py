"""Détection de fraude sur les transactions PyMoney."""

HEURE_FIN_NUIT = 5
SEUIL_NUIT = 50_000
FENETRE_RAFALE = "30min"
SEUIL_RAFALE = 3
FACTEUR_INHABITUEL = 10
MONTANT_MIN_ALERTE = 50_000

REGLES = ["alerte_nuit", "alerte_rafale", "alerte_inhabituel"]


def regle_nuit(df):
    """Marque les transactions importantes effectuées la nuit."""
    df["alerte_nuit"] = (df["heure"] < HEURE_FIN_NUIT) & (df["montant"] >= SEUIL_NUIT)
    return df


def regle_rafale(df):
    """Marque les transactions qui font partie d'une rafale."""
    df["nb_fenetre"] = (
        df.groupby("numero")
        .rolling(FENETRE_RAFALE, on="date")["montant"]
        .count()
        .values
    )
    df["alerte_rafale"] = df["nb_fenetre"] >= SEUIL_RAFALE
    return df


def regle_inhabituel(df):
    """Marque les montants très supérieurs aux habitudes du compte."""
    df["mediane_compte"] = df.groupby("numero")["montant"].transform("median")
    df["alerte_inhabituel"] = (
        (df["montant"] > FACTEUR_INHABITUEL * df["mediane_compte"])
        & (df["montant"] >= MONTANT_MIN_ALERTE)
    )
    return df


def comptes_a_surveiller(df):
    """Applique les règles et classe les comptes par nombre d'alertes."""
    df = regle_nuit(df)
    df = regle_rafale(df)
    df = regle_inhabituel(df)
    df["nb_alertes"] = df[REGLES].sum(axis=1)

    comptes = (
        df.groupby(["numero", "titulaire"])
        .agg(
            operations=("montant", "count"),
            alertes=("nb_alertes", "sum"),
            nuit=("alerte_nuit", "sum"),
            rafale=("alerte_rafale", "sum"),
            inhabituel=("alerte_inhabituel", "sum"),
        )
        .reset_index()
    )
    return comptes[comptes["alertes"] > 0].sort_values("alertes", ascending=False)
