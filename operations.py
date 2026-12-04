"""Fonctions métier de PyMoney."""

from datetime import date, datetime

from config import (
    GRILLE_RETRAIT,
    MONTANT_MIN,
    PLAFOND_JOUR,
    SOLDE_MAX,
    TAUX_TRANSFERT,
)


def formater_montant(montant):
    """Formate un montant : 12000 -> '12 000 FCFA'."""
    return f"{montant:,} FCFA".replace(",", " ")


def calculer_frais_retrait(montant):
    """Renvoie les frais d'un retrait selon la grille, ou None si le montant est trop élevé."""
    for limite, frais in GRILLE_RETRAIT:
        if montant <= limite:
            return frais
    return None


def calculer_frais_transfert(montant):
    """Renvoie les frais d'un transfert (1 %, arrondi inférieur)."""
    return montant * TAUX_TRANSFERT // 100


def ajouter_historique(compte, type_op, montant, frais, contrepartie=None):
    """Ajoute une transaction horodatée à l'historique du compte."""
    transaction = {
        "date": datetime.now().isoformat(timespec="seconds"),
        "type": type_op,
        "montant": montant,
        "frais": frais,
        "contrepartie": contrepartie,
    }
    compte["historique"].append(transaction)


def sorties_du_jour(compte):
    """Renvoie le total des retraits et transferts effectués aujourd'hui."""
    aujourd_hui = date.today().isoformat()
    return sum(
        transaction["montant"]
        for transaction in compte["historique"]
        if transaction["type"] in ("retrait", "transfert")
        and transaction["date"].startswith(aujourd_hui)
    )


def deposer(compte, montant):
    """Effectue un dépôt. Renvoie (succès, message)."""
    if montant < MONTANT_MIN:
        return False, f"Montant inférieur au minimum ({formater_montant(MONTANT_MIN)})"
    if compte["solde"] + montant > SOLDE_MAX:
        return False, f"Solde maximum dépassé ({formater_montant(SOLDE_MAX)})"
    compte["solde"] += montant
    ajouter_historique(compte, "depot", montant, 0)
    return True, f"Dépôt de {formater_montant(montant)}"


def retirer(compte, montant):
    """Effectue un retrait. Renvoie (succès, message)."""
    if montant < MONTANT_MIN:
        return False, f"Montant inférieur au minimum ({formater_montant(MONTANT_MIN)})"
    frais = calculer_frais_retrait(montant)
    if frais is None:
        return False, "Retrait refusé : montant trop élevé"
    if montant + frais > compte["solde"]:
        return False, "Solde insuffisant"
    if sorties_du_jour(compte) + montant > PLAFOND_JOUR:
        return False, "Plafond journalier atteint"
    compte["solde"] -= montant + frais
    ajouter_historique(compte, "retrait", montant, frais)
    return True, f"Retrait de {formater_montant(montant)} (frais : {formater_montant(frais)})"


def envoyer(comptes, num_source, num_dest, montant):
    """Effectue un transfert. Renvoie (succès, message)."""
    if num_dest not in comptes:
        return False, "Destinataire introuvable"
    if num_dest == num_source:
        return False, "Impossible d'envoyer de l'argent à soi-même"
    if montant < MONTANT_MIN:
        return False, f"Montant inférieur au minimum ({formater_montant(MONTANT_MIN)})"

    source = comptes[num_source]
    destination = comptes[num_dest]
    frais = calculer_frais_transfert(montant)

    if montant + frais > source["solde"]:
        return False, f"Solde insuffisant ({formater_montant(source['solde'])})"
    if destination["solde"] + montant > SOLDE_MAX:
        return False, "Le solde du destinataire dépasserait le maximum autorisé"
    if sorties_du_jour(source) + montant > PLAFOND_JOUR:
        return False, "Plafond journalier atteint"

    source["solde"] -= montant + frais
    destination["solde"] += montant
    ajouter_historique(source, "transfert", montant, frais, num_dest)
    return True, (
        f"Transfert de {formater_montant(montant)} vers "
        f"{destination['titulaire']} (frais : {formater_montant(frais)})"
    )


def afficher_historique(compte, tri="date"):
    """Affiche l'historique numéroté et le total des frais."""
    transactions = list(compte["historique"])
    if tri == "montant":
        transactions.sort(key=lambda transaction: transaction["montant"], reverse=True)
    else:
        transactions.sort(key=lambda transaction: transaction["date"])

    print("--- Historique ---")
    total_frais = 0
    for numero, transaction in enumerate(transactions, 1):
        horodatage = datetime.fromisoformat(transaction["date"]).strftime("%d/%m/%Y %H:%M")
        ligne = (
            f"{numero}. {horodatage}  {transaction['type']} "
            f"{formater_montant(transaction['montant'])}  "
            f"frais : {formater_montant(transaction['frais'])}"
        )
        if transaction["contrepartie"]:
            ligne += f"  vers {transaction['contrepartie']}"
        print(ligne)
        total_frais += transaction["frais"]
    print(f"Total des frais : {formater_montant(total_frais)}")


def connexion(comptes):
    """Demande un numéro jusqu'à ce qu'il existe. Renvoie le numéro."""
    while True:
        numero = input("Numéro de compte : ").strip()
        if numero in comptes:
            return numero
        print("Compte introuvable.")


def lire_montant(texte):
    """Lit un montant entier, ou renvoie None si la saisie est invalide."""
    saisie = input(texte).strip()
    if not saisie.isdigit():
        return None
    return int(saisie)
