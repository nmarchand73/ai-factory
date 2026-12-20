# Boutique : avis clients sans XSS

## L’idée
Mini fiche produit e-commerce avec panier et avis. Un avis peut contenir du HTML dangereux. Il doit s’afficher en **texte**, jamais s’exécuter. Un test doit empêcher de remettre `innerHTML` dans `app.js`.

## À faire
1. Rendre les avis avec `textContent` / DOM sûr uniquement.
2. Bouton « Simuler un avis XSS » + verdict OK si aucun `<img>` dans le fil.
3. `check.mjs` échoue sur toute affectation `innerHTML` dans `app.js`.
4. Pas de CDN / deps / `eval`.

## Comment vérifier
- Ajouter au panier marche
- Avis XSS → verdict OK, page intacte
- `npm test` passe ; échoue si on ajoute `innerHTML`

## Note factory
Path **B** · `SURFACES: security` · reviewers code + security
