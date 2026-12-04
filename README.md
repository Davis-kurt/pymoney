# PyMoney

Application de Mobile Money en ligne de commande, écrite en Python dans le cadre du cours.

## Présentation

PyMoney permet de gérer plusieurs comptes, d'effectuer des dépôts, des retraits et des transferts, de consulter l'historique, de sauvegarder les données dans un fichier JSON et d'exporter les transactions en CSV.

La dernière version ajoute l'analyse des transactions avec Pandas et un rapport de détection de fraude.

## Fonctionnalités

- connexion à un compte par son numéro
- dépôt, retrait et transfert avec calcul des frais
- plafond journalier et solde maximum
- historique horodaté
- sauvegarde automatique dans `comptes.json`
- export des transactions en CSV
- analyse des transactions et graphiques
- détection des transactions nocturnes, des rafales et des montants inhabituels
- rapport opérateur dans la console

## Structure

```text
pymoney/
├── main.py
├── config.py
├── donnees.py
├── operations.py
├── stockage.py
├── generateur.py
├── analyse.py
├── fraude.py
├── rapport.py
├── transactions.csv
├── pyproject.toml
├── uv.lock
└── README.md
```

| Fichier | Rôle |
|---------|------|
| `main.py` | connexion et menu principal |
| `config.py` | constantes et chemins des fichiers |
| `donnees.py` | comptes de départ |
| `operations.py` | dépôt, retrait, transfert et historique |
| `stockage.py` | sauvegarde JSON et export CSV |
| `generateur.py` | génération de transactions de test |
| `analyse.py` | nettoyage et statistiques avec Pandas |
| `fraude.py` | règles de détection de fraude |
| `rapport.py` | rapport opérateur et graphiques |

Le fichier `transactions.csv` est un jeu de démonstration d'environ 6 000 transactions sur trois mois. Il contient volontairement des doublons, des types mal écrits, des montants en texte et des valeurs manquantes pour illustrer le nettoyage, ainsi qu'un compte au comportement suspect pour la détection de fraude.

## Installation

Le projet utilise Python 3.15 et uv.

```bash
git clone git@github.com:Davis-kurt/pymoney.git
cd pymoney
uv sync
```

## Utilisation

```bash
uv run main.py
```

Menu principal :

| Choix | Action |
|-------|--------|
| 1 | afficher le solde |
| 2 | effectuer un dépôt |
| 3 | effectuer un retrait |
| 4 | effectuer un transfert |
| 5 | afficher l'historique |
| 6 | exporter les transactions en CSV |
| 8 | afficher les statistiques du compte |
| 0 | quitter |

Générer des transactions de test :

```bash
uv run generateur.py
```

Analyser les transactions :

```bash
uv run analyse.py
```

Produire le rapport de fraude :

```bash
uv run rapport.py
```

## Règles métier

| Règle | Valeur |
|-------|--------|
| montant minimum | 100 FCFA |
| solde maximum | 2 000 000 FCFA |
| plafond journalier | 1 000 000 FCFA |
| frais de transfert | 1 % du montant |
| frais de retrait | de 50 à 1 000 FCFA selon le montant |

Les valeurs sont définies dans `config.py`.

## Détection de fraude

Trois règles sont utilisées :

- transaction nocturne : retrait avant 5 h avec un montant supérieur ou égal à 50 000 FCFA
- rafale : au moins 3 transactions en 30 minutes sur le même compte
- montant inhabituel : montant supérieur à 10 fois la médiane du compte, avec un minimum de 50 000 FCFA

Les comptes qui déclenchent plusieurs alertes sont classés en premier.

## Auteurs

- HODONOU William : modules 5 à 8
- HONVOU David : modules 1 à 4
