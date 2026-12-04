# Changelog

## Module 5 - PyMoney v0.4

- Découpage du projet en `config.py`, `donnees.py`, `operations.py`, `generateur.py` et `main.py`.
- Horodatage de chaque transaction au format ISO.
- Calcul du plafond journalier à partir des dates de l'historique.
- Ajout du générateur de transactions reproductible avec une graine.
- Menu principal séparé des fonctions métier.

## Module 6 - PyMoney v0.5

- Les opérations lèvent désormais une `ValueError` au lieu de renvoyer `(bool, message)`.
- Ajout de `stockage.py` : chargement et sauvegarde JSON, export CSV.
- Chargement des comptes au démarrage et sauvegarde après chaque opération réussie.
- Saisies entières robustes avec `lire_entier`.
- Gestion d'un fichier de comptes absent ou corrompu.
- Ajout du menu 6 pour exporter toutes les transactions en CSV.
- Le générateur charge et sauvegarde désormais `comptes.json`.
- `comptes.json` et l'export CSV ajoutés au `.gitignore`.

## Module 7 - PyMoney v1.0

- Ajout de `analyse.py` : chargement et nettoyage complet du CSV exporté.
- Nettoyage des doublons, des types, des montants en texte, des frais et des titulaires manquants.
- Recalcul des frais de retrait et de transfert selon les règles métier.
- Statistiques globales et statistiques par compte.
- Génération de quatre graphiques PNG dans `graphiques/`.
- Ajout du menu 8 : export du CSV puis statistiques du compte connecté.
- Ajout des dépendances `pandas` et `matplotlib`.
- Ajout du jeu de démonstration `transactions.csv` : environ 6 000 transactions, défauts volontaires et compte suspect.

## Module 8 - PyMoney v2.0

- Ajout de `fraude.py` : règles nuit, rafale et montant inhabituel.
- Ajout de `comptes_a_surveiller` : classement des comptes par nombre d'alertes.
- Ajout de `rapport.py` : rapport en cinq sections dans la console.
- Export des transactions en alerte dans `rapport/alertes.csv`.
- Génération de trois graphiques dans `rapport/`.
- Numéros de compte masqués dans le rapport.
- Jeu de démonstration réduit à 20 transactions.
- Dossier `rapport/` ajouté au `.gitignore`.

## Documentation

- README simple : présentation, fonctionnalités, structure, installation, utilisation, règles métier, détection de fraude et auteurs.

## Style

- Docstrings raccourcies dans les modules 5 et 6.
- Suppression des emojis dans les messages du menu.
