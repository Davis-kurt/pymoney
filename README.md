<div align="center">

# 💸 PyMoney

### Application Mobile Money en Python

**De la transaction au rapport de détection de fraude**

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=20&pause=1200&color=2E9EF7&center=true&vCenter=true&width=800&lines=PyMoney+v2.0;D%C3%A9p%C3%B4t+%C2%B7+Retrait+%C2%B7+Transfert;Analyse+Pandas+%C2%B7+D%C3%A9tection+de+fraude;Projet+fil+rouge+du+cours+Python" alt="PyMoney" />

<br />

<img src="https://img.shields.io/badge/version-2.0-2ea44f?style=for-the-badge" />
<img src="https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/uv-pr%C3%AAt-000000?style=for-the-badge" />
<img src="https://img.shields.io/badge/statut-projet%20p%C3%A9dagogique-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/langue-Fran%C3%A7ais-1f6feb?style=for-the-badge" />

</div>

---

## Sommaire

- [Présentation](#présentation)
- [Fonctionnalités](#fonctionnalités)
- [Aperçu](#aperçu)
- [Architecture](#architecture)
- [Stack technique](#stack-technique)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Règles métier](#règles-métier)
- [Détection de fraude](#détection-de-fraude)
- [Feuille de route](#feuille-de-route)
- [Auteurs](#auteurs)

---

## Présentation

**PyMoney** est une application de Mobile Money en ligne de commande, écrite en Python dans le cadre du cours. Elle permet de gérer plusieurs comptes, d'effectuer des dépôts, des retraits et des transferts, de conserver un historique horodaté, d'exporter les transactions en CSV, de les analyser avec Pandas et de produire un rapport de détection de fraude.

Le projet suit une progression en huit modules, de la première variable jusqu'à une application complète, persistante et capable de repérer des comportements suspects.

> Un vrai projet, présentable dans un portfolio, avec une architecture découpée, des règles métier centralisées et des données de test reproductibles.

---

## Fonctionnalités

| Domaine | Ce que fait PyMoney |
|---------|---------------------|
| **Comptes** | Connexion par numéro, consultation du solde, plafond journalier |
| **Opérations** | Dépôt, retrait avec grille de frais, transfert à 1 % |
| **Historique** | Transactions horodatées, tri par date ou par montant |
| **Persistance** | Sauvegarde JSON après chaque opération, reprise au redémarrage |
| **Robustesse** | Saisies invalides gérées, fichier absent ou corrompu pris en charge |
| **Export** | CSV compatible Excel, une ligne par transaction |
| **Analyse** | Nettoyage, statistiques, classements et graphiques avec Pandas |
| **Sécurité** | Détection des transactions nocturnes, des rafales et des montants inhabituels |
| **Rapport** | Rapport opérateur en console, alertes CSV et graphiques PNG |

---

## Aperçu

```text
Numéro de compte : 0197123456
Bienvenue Awa Kone !

1.Solde  2.Dépôt  3.Retrait  4.Transfert  5.Historique  6.Exporter CSV  0.Quitter
Votre choix : 1
Solde : 25 000 FCFA
Disponible avant le plafond : 1 000 000 FCFA
```

```text
--- Historique ---
1. 04/12/2026 18:30  depot 3 000 FCFA  frais : 0 FCFA
2. 04/12/2026 18:31  retrait 2 000 FCFA  frais : 50 FCFA
3. 04/12/2026 18:32  transfert 5 000 FCFA  frais : 50 FCFA  vers 0166554433
Total des frais : 100 FCFA
```

---

## Architecture

```text
pymoney/
├── main.py          Point d'entrée, connexion et menu
├── config.py        Constantes métier et chemins des fichiers
├── donnees.py       Comptes de départ
├── operations.py    Dépôt, retrait, transfert, historique, frais
├── stockage.py      Chargement JSON, sauvegarde et export CSV
├── generateur.py    Générateur de transactions de test
├── analyse.py       Nettoyage et analyse Pandas
├── fraude.py        Règles de détection de fraude
├── rapport.py       Rapport opérateur et graphiques
├── pyproject.toml   Dépendances et configuration du projet
├── uv.lock          Versions exactes des dépendances
├── CHANGELOG.md     Suivi des évolutions
└── README.md        Documentation du projet
```

| Fichier | Responsabilité |
|---------|----------------|
| `main.py` | Connexion, menu et enchaînement des actions |
| `config.py` | Règles métier, grille de frais et chemins |
| `donnees.py` | Comptes utilisés au premier lancement |
| `operations.py` | Toutes les fonctions métier, sans affichage |
| `stockage.py` | Persistance JSON et export CSV |
| `generateur.py` | Données de test reproductibles avec une graine |
| `analyse.py` | Statistiques globales et par compte, graphiques |
| `fraude.py` | Règles nocturne, rafale et comportement inhabituel |
| `rapport.py` | Rapport opérateur complet dans `rapport/` |

---

## Stack technique

### Tech Stack · Matrice de Compétences

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=matplotlib&logoColor=white" />
  <img src="https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white" />
  <img src="https://img.shields.io/badge/CSV-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white" />
  <img src="https://img.shields.io/badge/uv-000000?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
  <img src="https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black" />
  <img src="https://img.shields.io/badge/VS_Code-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white" />
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" />
  <img src="https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/architecture-modulaire-6f42c1?style=for-the-badge" />
  <img src="https://img.shields.io/badge/code-document%C3%A9-2ea44f?style=for-the-badge" />
  <img src="https://img.shields.io/badge/r%C3%A8gles-centralis%C3%A9es-0e8a16?style=for-the-badge" />
  <img src="https://img.shields.io/badge/donn%C3%A9es-de%20test-f1e05a?style=for-the-badge&logoColor=black" />
</p>

---

## Installation

### Prérequis

- Python **3.15** ou supérieur
- [uv](https://docs.astral.sh/uv/) pour gérer l'environnement et les dépendances

### Démarrage rapide

```bash
git clone git@github.com:Davis-kurt/pymoney.git
cd pymoney
uv sync
uv run main.py
```

`uv sync` installe exactement les versions décrites dans `uv.lock`, sur toutes les machines.

---

## Utilisation

### Lancer l'application

```bash
uv run main.py
```

### Menu principal

| Choix | Action |
|-------|--------|
| `1` | Afficher le solde et le disponible avant plafond |
| `2` | Effectuer un dépôt |
| `3` | Effectuer un retrait |
| `4` | Effectuer un transfert |
| `5` | Afficher l'historique |
| `6` | Exporter toutes les transactions en CSV |
| `8` | Afficher les statistiques du compte connecté |
| `0` | Quitter |

### Générer des données de test

```bash
uv run generateur.py
```

Le générateur ajoute 20 transactions datées sur les 30 derniers jours, puis sauvegarde les comptes dans `comptes.json`. Avec une graine fixe, les données sont reproductibles :

```python
generer_transactions(comptes, 20, graine=42)
```

### Analyser les transactions

```bash
uv run analyse.py
```

Le script charge le CSV, applique tout le nettoyage, affiche les statistiques globales et enregistre les graphiques dans `graphiques/`.

### Produire le rapport opérateur

```bash
uv run rapport.py
```

Le rapport affiche cinq sections dans la console et crée :

- `rapport/alertes.csv` : toutes les transactions en alerte
- `rapport/*.png` : au moins trois graphiques, dont un consacré aux alertes

---

## Règles métier

| Règle | Valeur |
|-------|--------|
| Montant minimum d'une opération | `100 FCFA` |
| Solde maximum d'un compte | `2 000 000 FCFA` |
| Plafond journalier des sorties | `1 000 000 FCFA` |
| Frais de transfert | `1 %` du montant, arrondi inférieur |
| Frais de retrait | Grille par tranches, de `50` à `1 000 FCFA` |
| Montant maximum d'un retrait | `500 000 FCFA` |

Toutes ces valeurs sont centralisées dans `config.py`. Une seule modification suffit pour changer une règle dans toute l'application.

---

## Détection de fraude

PyMoney combine trois règles simples et explicables :

| Règle | Principe | Seuil |
|-------|----------|-------|
| **Nuit** | Un gros retrait en pleine nuit est suspect | Avant `5 h`, montant `>= 50 000 FCFA` |
| **Rafale** | Un compte vidé très vite enchaîne les opérations | `3` transactions en `30 min` |
| **Inhabituel** | Le montant dépasse largement les habitudes du compte | `> 10x` la médiane du compte et `>= 50 000 FCFA` |

Les comptes qui déclenchent plusieurs alertes sont classés en tête. Les seuils sont des constantes dans `fraude.py`, ce qui permet de les ajuster sans toucher à la logique.

> La médiane est préférée à la moyenne : les fraudes elles-mêmes gonfleraient la moyenne et masqueraient leur propre anomalie.

---

## Feuille de route

| Module | Version | Apprentissage | Livrable |
|--------|---------|---------------|----------|
| 1 | `v0.1` | Variables, types, conditions | Premier dépôt et premier retrait |
| 2 | `v0.1` | Boucles et structures de données | Plusieurs comptes et un menu |
| 3 | `v0.2` | Listes, dictionnaires, historique | Historique des opérations |
| 4 | `v0.3` | Fonctions et docstrings | Transferts et plafond journalier |
| 5 | `v0.4` | Modules et bibliothèque standard | Projet découpé, transactions horodatées |
| 6 | `v0.5` | Fichiers et exceptions | Persistance JSON et export CSV |
| 7 | `v1.0` | Pandas et Matplotlib | Analyse et graphiques |
| 8 | `v2.0` | Synthèse et détection | Rapport opérateur et alertes de fraude |

---

## Auteurs

| Nom | Rôle | Modules |
|-----|------|---------|
| **HODONOU William** · [@nyx-deb](https://github.com/nyx-deb) | Développement et analyse | Modules 5 à 8 |
| **HONVOU David** · [@Davis-kurt](https://github.com/Davis-kurt) | Fondations et structure | Modules 1 à 4 |

---

<div align="center">

**PyMoney v2.0** · Fait avec ❤️ et beaucoup de `print()` en Python

</div>
