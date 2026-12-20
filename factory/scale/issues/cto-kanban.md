# Todos : liste claire, urgents visibles

## L’idée
Une todo list utilisable : ajouter une tâche, la marquer faite, distinguer les urgentes. En ~10 secondes on doit voir ce qui reste et ce qui est prioritaire.

## À faire
1. Formulaire d’ajout (titre + option Urgent).
2. Colonnes À faire / Fait, compteurs, bascule OK / Réouvrir.
3. Style distinct pour les urgentes (impossible à rater).
4. DOM sûr (`textContent`) — pas d’`innerHTML` pour les titres.
5. Pas de nouvelle dépendance.

## Comment vérifier
- Ajouter / terminer / réouvrir fonctionne
- Les urgentes se voient tout de suite
- `npm test` passe

## Note factory
Path **C** · `SURFACES: ui` · reviewers code + ux + ui
