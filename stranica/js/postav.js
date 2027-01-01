// Postav: sobe, legende i tekstovi. Ovdje se mijenja sve što u muzeju piše.
// Pravilo legendi: opisuju, ne sude. Svaki eksponat ima svoj izgovor.

export const SOBE = {
  P: { ime: 'Predvorje',        r: [0, 13, 7, 20],   h: 4.5, susjedi: 'U O' },
  U: { ime: 'Ulica',            r: [0, 0, 8, 13],    h: 5.4, susjedi: 'P T H' },
  T: { ime: 'Nulta linija',         r: [8, 0, 20, 6],    h: 3.7, susjedi: 'U K' },
  K: { ime: 'Koncertna dvorana',r: [20, 0, 30, 7],   h: 5.6, susjedi: 'T S' },
  S: { ime: 'Blagovaonica',     r: [20, 7, 30, 12],  h: 3.5, susjedi: 'K V H' },
  V: { ime: 'Dvorana moći',     r: [20, 12, 30, 20], h: 5.6, susjedi: 'S W' },
  W: { ime: 'Vernisaž',         r: [14, 13, 20, 20], h: 4.0, susjedi: 'V O' },
  O: { ime: 'Galerija drugih',  r: [7, 13, 14, 20],  h: 3.6, susjedi: 'W P' },
  H: { ime: 'Promjenjivi postav', r: [8, 6, 20, 13], h: 5.0, susjedi: 'U S' },
};

// stop: [x, z, gleda u x, gleda u z, visina pogleda]
export const LEGENDE = [
  { id: 'red', soba: 'P', naslov: 'Red', tehnika: 'Tri figure, konop, strpljenje',
    tekst: 'Red je najstarija skupna izvedba na svijetu. Sudionici se ne poznaju, a svi znaju tko je sljedeći.',
    izgovor: 'Samo da nešto pitam.', stop: [2.05, 17.15, 1.95, 13.2, 1.5] },
  { id: 'svi', soba: 'P', naslov: 'Svi drugi', tehnika: 'Natpis na zidu. Autor: svi',
    tekst: 'Rečenica s kojom u muzej ulazi većina posjetitelja. Na izlazu je ista, samo ima potpis.',
    izgovor: 'Ne mislim na vas.', stop: [4.6, 16.9, 0, 16.9, 2.2] },
  { id: 'rjesenje', soba: 'P', naslov: 'Rješenje', tehnika: 'Prazan okvir, čavao',
    tekst: 'Mjesto za službenu odluku o tome je li nekultura kulturno dobro. Okvir čeka odgovor, kakav god bude.',
    izgovor: 'Predmet je u postupku.', stop: [4.8, 15.3, 7, 15.3, 1.6] },

  { id: 'auto', soba: 'U', naslov: 'Samo dvije minute', tehnika: 'Mramor, četiri žmigavca, 3,9 m',
    tekst: 'Spomenik automobilu koji je stao ondje gdje drugi prolaze. Žmigavci rade neprekidno od otvorenja.',
    izgovor: 'Samo dvije minute.', stop: [5.9, 11.9, 2.9, 9.6, .9] },
  { id: 'dozivanje', soba: 'U', naslov: 'Dozivanje', tehnika: 'Balkon, jedno ime, cijela ulica',
    tekst: 'Poruka je za jednu osobu, a primi je cijela ulica. Ivana se do danas nije javila.',
    izgovor: 'Vičem jer me ne čuje.', stop: [4.7, 7.4, 0, 6, 2.9] },
  { id: 'bez-vlasnika', soba: 'U', naslov: 'Bez vlasnika', tehnika: 'Bronca, sedam odljeva, mjerilo 1 : 1',
    tekst: 'Pas je poznat. Vlasnik nije. Jedan od odljeva nije odljev.',
    izgovor: 'On to inače nikad ne radi.', stop: [4.6, 6.3, 5.5, 3.9, .1] },
  { id: 'glas', soba: 'U', naslov: 'Glas', tehnika: 'Zvučnik, čaša, jedan slog',
    tekst: 'Glas koji u kvartu svi znaju, a nitko ga nije upoznao. Pojačava se kad mu okrenete leđa. Kad ga pogledate, utihne.',
    izgovor: 'Nemam sitno.', stop: [3.3, 3.1, 1.2, 1.1, 1.3] },

  { id: 'linija', soba: 'T', naslov: 'Nulta linija', tehnika: 'Vagon, svjetleći zaslon, tuđi razgovor',
    tekst: 'Vagon vozi od početka do kraja jednog telefonskog poziva. Zaslon prikazuje ono što bi ionako svi čuli.',
    izgovor: 'Halo, ne čujem te, u tramvaju sam.', stop: [9.9, 3, 19, 3, 1.6] },
  { id: 'mjesto', soba: 'T', naslov: 'Slobodno mjesto', tehnika: 'Jedno sjedalo, jedna gospođa koja stoji',
    tekst: 'Sjedalo je slobodno. Torbe su svoje već zauzele.',
    izgovor: 'Ona silazi na idućoj.', stop: [14.1, 3.05, 15.75, 3.9, 1.0] },

  { id: 'folija', soba: 'K', naslov: 'Folija za tijelo i orgulje', tehnika: 'Orgulje, 17 svirala, probava. Trajanje: 48 s',
    tekst: 'Tema je La Folia, stara više od tri stoljeća. Dionicu solista izvodi ono što se u dvoranama inače pripisuje stolcu.',
    izgovor: 'To je stolac.', stop: [24.9, 6.1, 24.9, 0, 2.3] },

  { id: 'vecera', soba: 'S', naslov: 'Večera za osmero', tehnika: 'Stol, osam gesta, šesnaest istina',
    tekst: 'Svaka kartica ima dvije strane. S jedne strane stola gesta prolazi, s druge ne prolazi. Obje su kartice točne.',
    izgovor: 'Kod nas je to normalno.', stop: [26.2, 8.15, 24.2, 9.6, .9] },

  { id: 'postament', soba: 'V', naslov: 'Znate li vi tko sam ja?', tehnika: 'Beton, postament bez spomenika',
    tekst: 'Mjesto je rezervirano. Ime se unosi naknadno.',
    izgovor: 'Nazovite samo šefa.', stop: [22.6, 14.6, 25.4, 16, 1.9] },
  { id: 'salter', soba: 'V', naslov: 'Dođite sutra', tehnika: 'Šalter, hrast, staklo, 3,2 m',
    tekst: 'Visina pulta mjerena je s druge strane stakla.',
    izgovor: 'Sustav je pao.', stop: [27.1, 16.2, 30, 16, 2.5] },
  { id: 'oni', soba: 'V', naslov: 'Oni', tehnika: 'Četrdeset megafona, dva zida, isti tekst',
    tekst: 'Jedan zid govori o drugome. Drugi govori o prvome. Tekst je od prve do zadnje riječi isti.',
    izgovor: 'Oni su počeli.', stop: [27.1, 16.2, 26.5, 12, 2.45] },
  { id: 'kuverta', soba: 'V', naslov: 'Ma nije trebalo', tehnika: 'Kuverta pod staklom',
    tekst: 'Sadržaj nije poznat. Svi ga znaju.',
    izgovor: 'To je samo znak pažnje.', stop: [22.3, 17.3, 22.3, 19, 1.1] },

  { id: 'vernisaz', soba: 'W', naslov: 'Vernisaž', tehnika: 'Sedam figura, motori, vino',
    tekst: 'Figure posjetitelju uvijek okreću leđa. Razgovor se nastavlja kad odete.',
    izgovor: 'Žao mi je, niste na popisu.', stop: [19, 17, 15, 16.2, 1.5] },
  { id: 'bez-naziva', soba: 'W', naslov: 'Bez naziva (bolja rasvjeta)', tehnika: 'Bronca, staklo, rasvjeta 5000 K',
    tekst: 'Isti odljev kao u Ulici. Ondje ga ljudi zaobilaze, ovdje oko njega stoje.',
    izgovor: 'Treba poznavati kontekst.', stop: [18.1, 15.3, 17, 16.5, 1.2] },

  { id: 'ispovijed', soba: 'O', naslov: 'Ispovijed u tijeku', tehnika: 'Kabina, zastor, tuđa tajna',
    tekst: 'Kabina prima jednu osobu. Zastor ne zadržava zvuk.',
    izgovor: 'Vrata su bila otvorena.', stop: [12.1, 16.8, 12.1, 19.4, 1.4] },
  { id: 'drugi', soba: 'O', naslov: 'Galerija drugih', tehnika: 'Četiri portreta, ulje',
    tekst: 'Vozač, vlasnik psa, susjed, službenik. Nitko od portretiranih nije se prepoznao.',
    izgovor: 'To nisam ja.', stop: [11.1, 15.7, 10.9, 13, 1.7] },

  { id: 'lapidarij', soba: 'H', sezona: 1, naslov: 'Lapidarij komentara', tehnika: 'Vapnenac, klesano',
    tekst: 'Komentari ispod članaka, uklesani kao rimski natpisi. Za razliku od originala, ovi se ne mogu obrisati.',
    izgovor: 'Samo iznosim svoje mišljenje.', stop: [9.9, 10.2, 14, 9, 1.3] },
  { id: 'rucnik', soba: 'H', sezona: 2, naslov: 'Ručnik, 6:12', tehnika: 'Dvadeset i tri ručnika, nijedan čovjek',
    tekst: 'Plaža je puna od zore. Prvi kupač dolazi oko deset.',
    izgovor: 'Odmah se vraćam, tu mi je ručnik.', stop: [9.9, 10.2, 14, 9.3, .2] },
  { id: 'susjedi', soba: 'H', sezona: 3, naslov: 'Poštovani susjedi', tehnika: 'Papir, ljepljiva traka, suzdržanost',
    tekst: 'Kućna pošta bez pošiljatelja. Potpis je uvijek isti: Stanari.',
    izgovor: 'Ne mislim ni na koga osobno.', stop: [9.9, 10.2, 14, 9, 1.7] },
];

export const SEZONE = { 1: 'Lapidarij komentara', 2: 'Ručnik, 6:12', 3: 'Poštovani susjedi' };

export const KOMENTARI = ['NISAM ČITAO ALI SRAMOTA', 'TKO JE OVO PLATIO', 'I JA SAM TO MOGAO', 'PRVI',
  'DOK SE VI ŠETATE NETKO RADI', 'GOOGLAJ MALO PA SE JAVI', 'A GDJE STE BILI DO SADA'];

export const OBAVIJESTI = [
  'Poštovani susjedi,\nmolimo osobu koja buši\nnedjeljom u 7 da\nprovjeri kalendar.\n\nStanari',
  'Nečiji tanjur je\npao s balkona.\nNaš auto ga je našao.\n\nStanari',
  'Lift nije smočnica.\n\nStanari',
  'Tko god pjeva pod\ntušem: druga kitica\nide drukčije.\n\nStanari',
  'Smeće ne zna samo\nsići s trećeg kata.\nPokušali smo.\n\nStanari',
  'Ponovno molimo.\n\n(vidi obavijest od\n3., 11. i 19.)\n\nStanari',
  'Bicikl u hodniku je\nlijep. I jučer je\nbio lijep.\n\nStanari',
  'Obavijest o\nskidanju obavijesti:\nne skidajte obavijesti.\n\nStanari',
];

// Kartice na stolu: [gesta, sjeverna strana, južna strana]; prolazi = 1
export const GESTE = [
  ['Srkanje juhe s rezancima', ['Japan', 'Znači da je dobro.', 1], ['Hrvatska', 'Znači da si sam.', 0]],
  ['Cipele u stanu', ['SAD', 'Uđi, samo uđi.', 1], ['Hrvatska', 'Evo papuče.', 0]],
  ['Prazan tanjur', ['Hrvatska', 'Bilo je fino.', 1], ['Kina, tradicionalno', 'Nije bilo dovoljno.', 0]],
  ['Jelo rukama', ['Etiopija', 'Tako se jede.', 1], ['Austrija', 'Pribor je s lijeve strane.', 0]],
  ['Ispuhivanje nosa za stolom', ['Japan', 'Molim vas, ne.', 0], ['Hrvatska', 'Nazdravlje.', 1]],
  ['Bez napojnice', ['SAD', 'Što smo vam skrivili?', 0], ['Japan', 'Naravno da nema.', 1]],
  ['Dolazak točno na vrijeme', ['Brazil', 'Domaćin je još pod tušem.', 0], ['Njemačka', 'Izvolite ući.', 1]],
  ['Palac gore', ['Iran, tradicionalno', 'Uvreda.', 0], ['Hrvatska', 'Super.', 1]],
];

export const LED = 'HALO?  ···  U TRAMVAJU SAM.  ···  NE, NE SMETAŠ.  ···  MA SAMO REČI.  ···  OPERIRALI SU GA, DA.  ···  DA, TAMO.  ···  NE MOGU GLASNIJE, IMA LJUDI.  ···  NE ČUJE NITKO.  ···  ';

export const ISPOVIJED = ['…i onda sam rekao da je to bio pas.', 'A mi nemamo psa.', 'Svi su pogledali pod stol.',
  'Baka je ustala i otvorila prozor.', 'Nikad više o tome nismo razgovarali.', 'Ali za Božić mi je kupila kost.'];
