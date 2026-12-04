# Changelog

## Non publié

### Correction

- Déplacement du code dans `src/pymoney/` pour respecter la structure attendue par `uv_build`, ce qui corrige l'échec de `uv sync`.
- Correction du point d'entrée `pymoney` : il pointe désormais vers `pymoney.main:main`, avec le code de `main.py` encapsulé dans une fonction `main()`.
