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

## Documentation

- README simple : présentation, fonctionnalités, structure, installation, utilisation, règles métier, détection de fraude et auteurs.

## Style

- Docstrings raccourcies dans les modules 5 et 6.
- Suppression des emojis dans les messages du menu.
