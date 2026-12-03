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
print("1. Dépot")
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