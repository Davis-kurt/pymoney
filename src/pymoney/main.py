def main():
                    # ----Module2----
    print("==============================")
    print("         PyMoney v0.1         ")
    print("==============================")
    # ===== PyMoney v0.1 =====

    # --- Données du compte ---
    numero    = "0197123456"
    titulaire = "Awa Kone"
    solde     = 25000

    # --- Règles métier ---
    MONTANT_MIN = 100
    SOLDE_MAX   = 2000000

    # TODO 1 : afficher l'en-tête (numéro masqué, solde formaté)
    print(f"Titulaire : {titulaire}")
    print(f"Compte    :{numero[ :2]}"+"****"+f"{numero[-4:]}")
    print(f'Solde     :{solde} FCFA')
    print("-----------------------------")

    # TODO 2 : afficher le menu et demander le choix
    print("1. Dépôt")
    print("2. Retrait")
    choix=int(input("Votre choix: "))
    if choix!=1 and choix!=2:
       reussi=False
       print("Choix invalide")
       exit( )
    # TODO 3 : demander le montant
    montant=input("Montant: ")
    if not montant.isdigit():
       print("Montant invalide")
       exit()
    else: montant=int(montant)
    #initialisation de la variable operation
    ope="Dépot"
    reussi=False
    # TODO 4 : traiter le dépôt
    if choix==1 and MONTANT_MIN<=montant and montant+solde<=SOLDE_MAX: 
        solde+=montant
        reussi=True
    elif choix==1 and MONTANT_MIN>montant:
        print(f"Votre montant est inférieur au montant minimum {MONTANT_MIN}")
    elif choix==1 and montant+solde>SOLDE_MAX:
        print(f"Votre montant est supérieur au solde maximum{SOLDE_MAX}")
    # TODO 5 : traiter le retrait (calcul des frais, vérification du solde)
    #initialisation de frais
    frais=0
    if choix==2:
        ope="Retrait"
        if 100<=montant<=5000:
            frais=50
            if montant+frais<=solde:
             confirmation = input("Confirmer le retrait (o/n) ? : ")
             if confirmation.lower()=="o":
              solde-=(montant+frais)
              reussi=True
             else: print("Opération annulée")
            else: print("Solde insuffisant")
        elif 5001<=montant<=20000:
            frais=150
            if montant+frais<=solde:
              confirmation = input("Confirmer le retrait (o/n) ? : ")
              if confirmation.lower()=="o":
               solde-=(montant+frais)
               reussi=True
              else:print("Opération annulée")

            else: print("Solde insuffisant")
        elif 20001<=montant<=100000:
            frais=400
            if montant+frais<=solde:
             confirmation = input("Confirmer le retrait (o/n) ? : ")
             if confirmation.lower()=="o":
              solde-=(montant+frais)
              reussi=True
             else: print("Opération annulée")
            else: print("Solde insuffisant")
        elif 100001<=montant<=500000:
            frais=1000
            if montant+frais<=solde:
             confirmation = input("Confirmer le retrait (o/n) ? : ")
             if confirmation.lower()=="o":
              solde-=(montant+frais)
              reussi=True
             else: print("Opération annulée")
            else: print("Solde insuffisant")
        elif montant>500000:
            print("Montant supérieur au montant maximum valide")
        else :
            print("Montant inférieur au minimum")
    # TODO 6 : afficher le reçu
    if reussi==True:
     print("---------------------------")
     print("REÇU")
     print(f"Opération : {ope}")
     print(f"Montant   : {montant} FCFA")
     print(f"Frais     : {frais} FCFA")
     alerte =""
     if solde<1000:
        alerte="🔴"
     print(f"Solde     : {solde} FCFA {alerte}")
     print("============================")

                                        #Module3
     # ===== PyMoney v0.2 =====

    # --- Règles métier ---
    MONTANT_MIN = 100
    SOLDE_MAX   = 2000000
    GRILLE_RETRAIT = [
        (5000, 50),
        (20000, 150),
        (100000, 400),
        (500000, 1000),
    ]

    # --- Données ---
    comptes = {
        "0197123456": {"titulaire": "Awa Kone",    "solde": 25000,  "historique": []},
        "0166554433": {"titulaire": "Kofi Mensah", "solde": 8000,   "historique": []},
        "0152223344": {"titulaire": "Fatou Diallo", "solde": 150000, "historique": []},
    }
    comptes_bloques = {"016654435": {"titulaire": "John Doe", "solde": 5000, "historique": []}}
    print("=== PyMoney v0.2 ===")

    # TODO 1 : connexion — boucle jusqu'à un numéro existant
    echecs=0
    while True:
       numero=input("Numéro de compte: ")
       if numero in comptes_bloques:
          print("Compte bloquée ")
       elif numero in comptes:
          print(f"Numéro de compte : {numero}")
          break   
       else: 
         print("Compte introuvable.")
         echecs+=1
         if echecs==3:
            print("Trop de tentative , accès bloquée.")
    print(f"Bienvenue {comptes[numero]["titulaire"]} !")

    # TODO 2 : boucle du menu principal
    compte=comptes[numero]
    while True:
       print("1.Solde  2.Dépôt  3.Retrait  4.Historique  5.Retraits   0.Quitter")
       choix=input("Votre choix: ")
       if not choix.isdigit():
            print("Choix invalide")
            continue
       else:choix = int(choix)
     
    #   TODO 2.1 : solde
       if choix==1:
          print(f"Solde: {compte["solde"]} FCFA")


    #   TODO 2.2 : dépôt + ajout à l'historique
       elif choix==2:
         montant=input("Montant: ")
    
         if not montant.isdigit():
           print("Montant invalide")
           continue
         else: montant=int(montant)
         if  MONTANT_MIN<=montant and montant+compte["solde"]<=SOLDE_MAX: 
          compte["solde"]+=montant
          compte["historique"].append(("Dépôt",montant,0))
          print(f"✅ Dépôt de {montant} FCFA")
         elif MONTANT_MIN>montant:
          print(f"Votre montant est inférieur au montant minimum {MONTANT_MIN}")
         elif  montant+compte["solde"]>SOLDE_MAX:
          print(f"Votre montant est supérieur au solde maximum{SOLDE_MAX}")


    #   TODO 2.3 : retrait avec la grille + ajout à l'historique
       elif choix==3:
            montant=input("Montant: ")
            if not montant.isdigit():
               print("Montant invalide")
               continue
            else: montant=int(montant)
            frais=0
            for limite,f in GRILLE_RETRAIT:
               if montant<=limite:
                  frais=f
                  break
            if frais==0:
               print("Montant supérieur à la limite retrait")
            elif montant<MONTANT_MIN:
               print(f"Montant inférieur au minimum ({MONTANT_MIN})")
            elif montant+frais>compte["solde"]:
               print("Solde insuffisant")

            elif montant+frais<=compte["solde"]:
               confirm=input("Confirmer le retrait(o/n)? : ")
               if confirm.lower()=="o":
                  compte["solde"]-=(montant+frais)
                  compte["historique"].append(("Retrait",montant,frais))
                  print(f"✅ Retrait de {montant} FCFA avec {frais} FCFA de frais")
               else: print("Opération annulée")
    #   TODO 2.4 : historique numéroté + total des frais
       elif choix==4:
            print("--- Historique ---")
            total_frais=0
            for i,(op,montant,frais) in enumerate(compte["historique"],1):
               print(f"{i}. {op} de {montant} FCFA avec {frais} FCFA de frais")
               total_frais+=frais
            print(f"Total des frais : {total_frais} FCFA")
    #   TODO 2.5 : quitter
       elif choix==0:
          print(f"À bientot {compte["titulaire"]} !")
          break
         #Ajout du choix 5
       elif choix==5:
            print("=== Retraits ===")
            for i,(op,montant,frais) in enumerate(compte["historique"],1):
               if op=="Retrait":
                  print(f"{i}. Retrait de {montant} FCFA avec {frais} FCFA de frais")

    #   TODO 2.6 : choix invalide
       else:
          print("Choix invalide")
    


if __name__ == "__main__":
    main()
