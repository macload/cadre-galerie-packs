# Packs d'œuvres de Cadre Galerie

Images téléchargées par l'appli Android « Cadre Galerie » (écran « Œuvres d'art »).

- `catalog.json` : liste des packs (nom, description, nombre d'œuvres, taille, version, miniature de couverture).
- `<pack>.json` : les œuvres d'un pack (fichier, miniature, titre, artiste, année, source, licence).
- `<pack>/` : images (1 600 px au plus) et `thumbs/` (320 px).

Toutes les œuvres sont dans le domaine public ; détail des sources dans `SOURCES.md`.
Pour ajouter un pack : déposer son dossier et son `.json`, puis l'ajouter à `catalog.json`. Changer une image d'un pack existant : augmenter sa `version` dans le catalogue (l'appli propose alors « Mettre à jour »).
