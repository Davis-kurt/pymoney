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


                                #Module4  
 # ===== PyMoney v0.3 =====

MONTANT_MIN    = 100
SOLDE_MAX      = 2000000
PLAFOND_JOUR   = 1000000
TAUX_TRANSFERT = 1   # en %
GRILLE_RETRAIT = [(5000, 50), (20000, 150), (100000, 400), (500000, 1000)]

comptes = {
    "0197123456": {"titulaire": "Awa Kone",     "solde": 25000,  "historique": [], "sorties_jour": 0},
    "0166554433": {"titulaire": "Kofi Mensah",  "solde": 8000,   "historique": [], "sorties_jour": 0},
    "0152223344": {"titulaire": "Fatou Diallo", "solde": 150000, "historique": [], "sorties_jour": 0},
}


def formater_montant(montant):
    """Formate un montant : 12000 -> '12 000 FCFA'."""
    # TODO 
    return f"{montant:,} FCFA".replace(",", " ")


def calculer_frais_retrait(montant):
    """Renvoie les frais d'un retrait selon la grille, ou None si le montant est trop élevé."""
    # TODO
    for limite,frais in GRILLE_RETRAIT:
       if montant<=limite:
          return frais
    return None


def calculer_frais_transfert(montant):
    """Renvoie les frais d'un transfert (1 %, arrondi inférieur)."""
    # TODO
    return montant*TAUX_TRANSFERT // 100


def ajouter_historique(compte, type_op, montant, frais, contrepartie=None):
    """Ajoute une transaction à l'historique du compte."""
    # TODO
    compte["historique"].append((type_op,montant,frais,contrepartie))


def deposer(compte, montant):
    """Effectue un dépôt. Renvoie (succès, message)."""
    # TODO
    if montant < MONTANT_MIN:
       return False, f"Montant inférieur au minimum({formater_montant(MONTANT_MIN)})"
    elif compte["solde"] + montant >SOLDE_MAX:
       return False, f"Solde maximum dépassé({formater_montant(SOLDE_MAX)})"
    else:
       compte["solde"]+=montant
       ajouter_historique(compte,"Dépot",montant,0)
       return True, f"Dépot de {formater_montant(montant)}"


def retirer(compte, montant):
    """Effectue un retrait. Renvoie (succès, message)."""
    # TODO
    if montant<MONTANT_MIN:
       return False, f"Montant inférieur au minimun ({formater_montant(MONTANT_MIN)})"
    frais=calculer_frais_retrait(montant)
    if frais is None:
       return False, "Retrait refusé : montant trop élevé"
    if montant+frais>compte["solde"]:
       return False, "Solde insuffisant"
    if compte["sorties_jour"]+montant>PLAFOND_JOUR:
       return False, "Plafond journalier atteint"
    compte["solde"]-=montant +frais
    compte["sorties_jour"]+=montant
    ajouter_historique(compte,"Retrait",montant,frais)
    return True, f"Retrait de {formater_montant(montant)} (frais : {formater_montant(frais)})"
    


def envoyer(comptes, num_source, num_dest, montant):
    """Effectue un transfert. Renvoie (succès, message)."""
    # TODO
    if num_dest not in comptes:
       return False, "Destinataire introuvable"
    if num_dest==num_source:
       return False, "Impossible d'envoyer de l'argent à soi-meme"
    source=comptes[num_source]
    dest=comptes[num_dest]
    if montant< MONTANT_MIN:
       return False, f"Montant inférieur au minimum ({formater_montant(MONTANT_MIN)})"
    frais=calculer_frais_transfert(montant)
    if montant+frais> source["solde"]:
       return False, f"Solde insuffisant({formater_montant(source['solde'])})"
    if dest["solde"]+montant>SOLDE_MAX:
       return False, "Le solde du destinataire dépasserait le maximum autorisé"
    if source["sorties_jour"]+montant>PLAFOND_JOUR:
       return False, "Plafond journalier atteint"
    source["solde"]-=montant+frais
    dest["solde"]+= montant
    source["sorties_jour"]+=montant
    ajouter_historique(source,"Transfert",montant,frais,dest["titulaire"])
    return True, f"Transfert de {formater_montant(montant)} vers {dest['titulaire']} (frais : {formater_montant(frais)})"


def afficher_historique(compte, tri="date"):
    """Affiche l'historique numéroté et le total des frais."""
    # TODO
    transactions=compte["historique"]
    if tri=="montant":
       transactions=sorted(transactions,key=montant_de,reverse=True)

    print("--- Historique ---")
    total_frais=0
    for i,(type_op,montant,frais,contrepartie) in enumerate(transactions,1):
       if contrepartie is None:
        print(f'{i}. {type_op}  {formater_montant(montant)}  frais : {frais}')
       else:
          print(f"{i}. {type_op} {formater_montant(montant)}  frais : {frais} vers {contrepartie}")
       total_frais+=frais
       i+=1
    print(f"Total des frais : {formater_montant(total_frais)}")


def connexion(comptes):
    """Demande un numéro jusqu'à ce qu'il existe. Renvoie le numéro."""
    # TODO
    while True:
       numero=input("Numéro de compte : ")
       if numero in comptes:
          return numero
       print("Compte introuvable.")

       #ajout d'une fonction supplémentaire pour la lecture du montant

def lire_montant(texte):
   saisie=input(texte)
   if not saisie.isdigit():
      return None
   return int(saisie)
#ajout de la fonction qui donne le montant d'une transaction nécessaire pour la partie bonus du tp
def montant_de(transaction):
   return transaction[1]

# ===== Programme principal =====
# TODO : connexion puis boucle du menu, qui appelle les fonctions et affiche leurs messages
numero=connexion(comptes)
compte=comptes[numero]
print(f"Bienvenue  {compte["titulaire"]} !")

while True:
   print("1.solde  2.Dépot  3.Retrait  4.Transfert  5.Historique  0.Quitter")
   choix=input("Votre choix : ")
   if not choix.isdigit():
      print("choix invalide")
      continue
   choix=int(choix)

   if choix==1:
      print(f"Solde : {formater_montant(compte['solde'])}")
      reste=PLAFOND_JOUR-compte["sorties_jour"]
      print(f"Disponible avant le plafond : {formater_montant(reste)}")
   elif choix==2:
      montant= lire_montant("Montant : ")
      if montant is None:
         print("⛔ Montant invalide")
      else:
         ok, message=deposer(compte,montant)
         print("✅" if ok else "⛔",message)
   elif choix==3:
      montant=lire_montant("Montant : ")
      if montant is None:
         print("⛔ Montant invalide")
      else:
         ok, message=retirer(compte,montant)
         print("✅" if ok else "⛔", message)
   elif choix==4:
      num_dest=input("Numéro du destinataire : ")
      montant=lire_montant("Montant : ")
      if montant is None:
         print("⛔ Montant invalide")
      else:
         ok, message=envoyer(comptes,numero,num_dest,montant)
         print("✅" if ok else "⛔", message)
   elif choix==5:
      print("Trier par : 1.Date d'ajout 2.Montant décroissant ")
      mode=input("Votre choix : ")
      if mode=="2":
         afficher_historique(compte,"montant")
      else:
       afficher_historique(compte)
   elif choix==0:
      print(f"A bentot {compte['titulaire']} !")
      break
   else:
      print ("choix invalide")