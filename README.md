# Muzej nekulture

Virtualni muzej u 3D-u: https://mpejk.github.io/muzej-nekulture/

Stalni postav tuđe nekulture. Na kraju su soba s ogledalom i soba „Bit će bolje“, a iza nje kafić, suvenirnica i zahod čiji su zidovi knjiga dojmova. Petnaest prostorija, 90 izložaka, jedan smjer. Iz kafića se izlazi u predvorje, tamo gdje je sve počelo.

Svako spremanje na granu `main` objavljuje mapu `stranica`.

## Gdje se što mijenja

| Što | Datoteka |
| --- | --- |
| Izlošci: naslovi, opisi, izgovori, mjesta; roba u suvenirnici | `stranica/js/postav.js` |
| Engleski | `stranica/js/en.js`, `stranica/js/zid-en.js` |
| Sve što se čuje: audiovodič, razgovori, obrazac 5b | `stranica/js/scene.js` |
| Radnje posjetitelja, slikanje, račun, dosje | `stranica/js/dozivljaji.js` |
| Kretanje, vođenje, sučelje | `stranica/js/muzej.js` |
| Soba „Bit će bolje“: žaruljice i lančić | `stranica/js/sutra.js`, raspored žaruljica `studio/zarulje.mjs`, kartice `studio/sutra.mjs` |
| Učitavanje i prikaz soba | `stranica/js/svijet.js` |
| Izgled soba | `studio/sobe1.py` do `sobe4.py` |
| Portreti i slike | `studio/portreti.py` |
| Pas kraj zlatnog dreka | `studio/pas.py` (piše `pas.npz`, treba scikit-image) |
| Natpisi na zidovima | `studio/natpisi.mjs` i datoteke koje uvozi (`povijest.mjs`, `suvenirnica.mjs`, `uzvanici.mjs`…) |
| Ulica iza tramvajskih prozora: lijevo nekultura, desno kultura | `studio/fasade.py`, `studio/fasade.mjs`, `studio/grad.mjs` |
| Zvuk i govor | `studio/zvuci.py`, `studio/eleven.py` |
| Cajke u tramvaju i glazba zadnje sobe | `studio/cajke.py`, `studio/glazba.py` |
| Mozartove note | `studio/mozart.svg` |
| Hrvatski naglasci: mjerenje i rječnik | `studio/naglasak.py`, `studio/naglasci.json` |

Natpis na zidu je slika, a govor je snimka. Kad se promijeni tekst, treba ponovno izraditi i jedno i drugo.

```bash
cd studio
bash sve.sh B                      # ponovno izračuna svjetlo jedne sobe (Blender kao Python modul)
python materijali.py               # prebaci sobe i teksture u stranica/
node natpisi.mjs <fontovi> ../stranica/s '<dio imena>'
python eleven.py && python zvuci.py g && python zvuci.py spoji
```

`studio/provjera_natpisa.py P U ...` provjerava vidi li se svaki natpis cijel s mjesta s kojeg se čita.

Skripte traže radnu mapu s fontovima, modelima i glasovima. Zadaje se varijablom `RAD`.

## Mjerenja

```bash
node studio/proba.mjs studio/trajanje.mjs    # koliko traje obilazak raznim posjetiteljima
node studio/proba.mjs studio/kapacitet.mjs   # koliko ljudi stane po sobama
```

Obje brojke su procjene. Stvaran kapacitet određuje elaborat zaštite od požara za konkretan prostor.

## Zasluge

- 3D modeli, teksture i osvjetljenje: [Poly Haven](https://polyhaven.com) (CC0)
- Hidrant: Gonçalo Felício, [Poly Haven](https://polyhaven.com) (CC0)
- Auto: [CarConcept](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/CarConcept), Khronos glTF Sample Assets (CC BY 4.0), © 2024 Darmstadt Graphics Group GmbH, autor Eric Chadwick, prilagođen
- Likovi: [MakeHuman](http://www.makehumancommunity.org) (CC0)
- Zvučni efekti: [Freesound](https://freesound.org), samo snimke s licencom CC0
- Govor, cajke u tramvaju i glazba zadnje sobe: sintetizirani, [ElevenLabs](https://elevenlabs.io)
- Note Mozartova kanona K. 231: prijepis s izdanja Breitkopf & Härtel iz 1877. (javno dobro)
- Prikaz: [three.js](https://threejs.org) (MIT)
- Fontovi: Marcellus, Hanken Grotesk, Caveat (SIL OFL)
