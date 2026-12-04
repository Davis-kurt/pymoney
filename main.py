"""Point d'entrée de PyMoney v0.4."""

from config import PLAFOND_JOUR
from donnees import comptes
from operations import (
    afficher_historique,
    connexion,
    deposer,
    envoyer,
    formater_montant,
    lire_montant,
    retirer,
    sorties_du_jour,
)


def main():
    numero = connexion(comptes)
    compte = comptes[numero]
    print(f"Bienvenue {compte['titulaire']} !")

    while True:
        print("1.Solde  2.Dépôt  3.Retrait  4.Transfert  5.Historique  0.Quitter")
        choix = input("Votre choix : ").strip()
        if not choix.isdigit():
            print("Choix invalide")
            continue
        choix = int(choix)

        if choix == 1:
            print(f"Solde : {formater_montant(compte['solde'])}")
            reste = PLAFOND_JOUR - sorties_du_jour(compte)
            print(f"Disponible avant le plafond : {formater_montant(reste)}")
        elif choix == 2:
            montant = lire_montant("Montant : ")
            if montant is None:
                print("⛔ Montant invalide")
            else:
                ok, message = deposer(compte, montant)
                print("✅" if ok else "⛔", message)
        elif choix == 3:
            montant = lire_montant("Montant : ")
            if montant is None:
                print("⛔ Montant invalide")
            else:
                ok, message = retirer(compte, montant)
                print("✅" if ok else "⛔", message)
        elif choix == 4:
            num_dest = input("Numéro du destinataire : ").strip()
            montant = lire_montant("Montant : ")
            if montant is None:
                print("⛔ Montant invalide")
            else:
                ok, message = envoyer(comptes, numero, num_dest, montant)
                print("✅" if ok else "⛔", message)
        elif choix == 5:
            print("Trier par : 1.Date d'ajout 2.Montant décroissant")
            mode = input("Votre choix : ").strip()
            afficher_historique(compte, "montant" if mode == "2" else "date")
        elif choix == 0:
            print(f"À bientôt {compte['titulaire']} !")
            break
        else:
            print("Choix invalide")


if __name__ == "__main__":
    main()
