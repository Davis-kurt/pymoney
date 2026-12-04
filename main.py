"""Point d'entrée de PyMoney."""

from analyse import afficher_statistiques, charger_transactions, statistiques_compte
from config import CHEMIN_COMPTES, CHEMIN_EXPORT, MONTANT_MIN, PLAFOND_JOUR
from operations import (
    afficher_historique,
    connexion,
    deposer,
    envoyer,
    formater_montant,
    lire_entier,
    retirer,
    sorties_du_jour,
)
from stockage import charger_comptes, exporter_csv, sauvegarder_comptes


def main():
    comptes = charger_comptes(CHEMIN_COMPTES)
    numero = connexion(comptes)
    compte = comptes[numero]
    print(f"Bienvenue {compte['titulaire']} !")

    while True:
        print(
            "1.Solde  2.Dépôt  3.Retrait  4.Transfert  "
            "5.Historique  6.Exporter CSV  8.Mes stats  0.Quitter"
        )
        choix = lire_entier("Votre choix : ", 0)

        if choix == 1:
            print(f"Solde : {formater_montant(compte['solde'])}")
            reste = PLAFOND_JOUR - sorties_du_jour(compte)
            print(f"Disponible avant le plafond : {formater_montant(reste)}")
        elif choix == 2:
            montant = lire_entier("Montant : ", MONTANT_MIN)
            try:
                message = deposer(compte, montant)
            except ValueError as erreur:
                print("Erreur :", erreur)
            else:
                sauvegarder_comptes(comptes, CHEMIN_COMPTES)
                print(message)
        elif choix == 3:
            montant = lire_entier("Montant : ", MONTANT_MIN)
            try:
                message = retirer(compte, montant)
            except ValueError as erreur:
                print("Erreur :", erreur)
            else:
                sauvegarder_comptes(comptes, CHEMIN_COMPTES)
                print(message)
        elif choix == 4:
            num_dest = input("Numéro du destinataire : ").strip()
            montant = lire_entier("Montant : ", MONTANT_MIN)
            try:
                message = envoyer(comptes, numero, num_dest, montant)
            except ValueError as erreur:
                print("Erreur :", erreur)
            else:
                sauvegarder_comptes(comptes, CHEMIN_COMPTES)
                print(message)
        elif choix == 5:
            print("Trier par : 1.Date d'ajout 2.Montant décroissant")
            mode = lire_entier("Votre choix : ", 0)
            afficher_historique(compte, "montant" if mode == 2 else "date")
        elif choix == 6:
            nombre = exporter_csv(comptes, CHEMIN_EXPORT)
            print(f"{nombre} transaction(s) exportée(s) vers {CHEMIN_EXPORT}")
        elif choix == 8:
            nombre = exporter_csv(comptes, CHEMIN_EXPORT)
            print(f"{nombre} transaction(s) exportée(s) vers {CHEMIN_EXPORT}")
            df = charger_transactions(CHEMIN_EXPORT)
            try:
                stats = statistiques_compte(df, numero)
            except ValueError as erreur:
                print("Erreur :", erreur)
            else:
                afficher_statistiques(stats, f"Statistiques de {compte['titulaire']}")
        elif choix == 0:
            print(f"À bientôt {compte['titulaire']} !")
            break
        else:
            print("Choix invalide")


if __name__ == "__main__":
    main()
