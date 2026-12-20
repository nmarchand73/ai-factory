# Studio 3D : réessayer le chargement du modèle

## L’idée
Page de visualiseur 3D. Le fichier `lampe.glb` vient d’un CDN instable (503 / coupure). Aujourd’hui la démo réessaie à la main. On veut `retryWithBackoff` pour ça.

## À faire
1. Ajouter `retryWithBackoff(fn, options)` dans `index.js` (délai exponentiel plafonné, ~3 essais par défaut).
2. L’utiliser dans `demo.mjs` (et si possible `viz.js`) autour de `flakyUpstream`.
3. Tests : succès immédiat ; succès après échecs ; plus d’essais ; `maxDelayMs` respecté.
4. Pas de nouvelle dépendance.

## Comment vérifier
- `npm test` passe
- Page :8766 ou `node demo.mjs` : échecs puis modèle / asset OK

## Note factory
Path **A** · `SURFACES: none` · reviewer code
