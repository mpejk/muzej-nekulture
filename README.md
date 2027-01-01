# Muzej nekulture

Virtualna 3D šetnja: https://mpejk.github.io/muzej-nekulture/

Svako spremanje na granu `main` objavljuje mapu `stranica`.

## Gdje se što mijenja

| Što | Datoteka |
| --- | --- |
| Tekstovi, legende, izgovori, sezone | `stranica/js/postav.js` |
| Natpisi i slike | `stranica/js/slike.js` |
| Zvuk i koncert | `stranica/js/zvuk.js` |
| Kretanje i ponašanje | `stranica/js/muzej.js` |
| Prostor, eksponati, rasvjeta | `izrada/svijet.mjs` |

Tekstovi se mijenjaju izravno. Nakon promjene prostora ili rasvjete treba ponovno izračunati svjetlo (oko 5 minuta):

```bash
cd izrada && npm install && node osvjetljenje.mjs
```

Brzi proračun za probu traje manje od minute:

```bash
cd izrada && FAST=1 node osvjetljenje.mjs
```
