// Soba „Sutra": kartice uz žaruljice i nebo na zidovima. Uz to tri prizora koje ljudi sami požele za pozadinu.
export const KARTICE = [
  ['Ustala mi je cura s mobitelom. Digla je glavu i vidjela me.', 'A girl with a phone gave me her seat. She looked up and saw me.'],
  ['Pridržao mi je vrata, a ja još na parkingu.', 'He held the door while I was still in the car park.'],
  ['Susjed buši u jedanaest, ne u sedam.', 'My neighbour drills at eleven, not at seven.'],
  ['Pustili me preko reda. Imala sam samo kruh.', 'They let me go first. I only had a loaf of bread.'],
  ['Pokupila je i tuđi drek.', 'She picked up after someone else’s dog, too.'],
  ['Parkirao dalje pa prošetao.', 'Parked further away and walked.'],
  ['Vratio mi novčanik. I sitniš je bio unutra.', 'He gave me my wallet back. Even the change was in it.'],
  ['Na šalteru su mi našli obrazac 5a!', 'At the counter they found me form 5a!'],
  ['Stručnjak je rekao „ne znam“.', 'The expert said “I don’t know”.'],
  ['Ugasio je mobitel prije koncerta. Sam od sebe.', 'He switched his phone off before the concert. Unprompted.'],
  ['Odnio mi je kolica na treći kat.', 'He carried the pram up to the third floor for me.'],
  ['ŽMIGAVAC! U ZAGREBU!', 'AN INDICATOR! IN ZAGREB!'],
  ['Na poruci u haustoru pisalo je „molim“.', 'The note in our hallway said “please”.'],
  ['Trčala sam, a vozač me čekao.', 'I was running and the driver waited.'],
  ['Ivana je sišla. Pijemo kavu.', 'Ivana came down. We’re having coffee.'],
  ['„Krivo sam rekao.“ Moj tata, 2026.', '“I was wrong.” My dad, 2026.'],
  ['Nazvala je samo da pita kako sam.', 'She rang just to ask how I was.'],
  ['Ostavio mi je zadnji kanape.', 'He left me the last canapé.'],
  ['Skinuo ruksak prije nego što sam išta rekla.', 'He took his rucksack off before I said a word.'],
  ['Opušak u džep, pa u kantu.', 'Cigarette butt in the pocket, then in the bin.'],
  ['U liftu su mi rekli „dobar dan“. Svi.', 'They said hello in the lift. All of them.'],
  ['Netko mi je napumpao gumu na biciklu. Ne znam tko.', 'Somebody pumped up my bike tyre. I don’t know who.'],
  ['Pohvalila mi je kolač. Bio je suh.', 'She praised my cake. It was dry.'],
  ['Stišali su prije nego što sam pokucala.', 'They turned it down before I knocked.'],
];
const RUKE = [['Pat', 1, '#1c3c9c'], ['Kal', .88, '#26241f'], ['Cav', 1.18, '#1d5a3c'], ['Bad', .86, '#26241f'], ['Sha', .84, '#7a2320'], ['Man', .9, '#1c3c9c']];
const SPONZORI = [['Veza i poznanstvo', 'Friends in High Places'], ['Preko reda d.o.o.', 'Queue Jump Ltd'], ['Znaš ti tko sam ja', 'Do You Know Who I Am'], ['Bratić iz općine', 'A Cousin at City Hall'], ['Besplatno vino', 'Free Wine'], ['Samo nešto pitam', 'Just a Quick Question'], ['Može bez računa', 'Cash, No Receipt']];
export function sutra(d) {
  KARTICE.forEach(([h, e], i) => { const [f, k, b] = RUKE[i % 6], px = (h.length < 30 ? 50 : h.length < 46 ? 44 : 38) * k; d('l/' + i, .22, .15, 440, `<div class="abs c" style="inset:30px 22px 14px;text-wrap:balance;color:${b}"><div style="font:${f === 'Cav' ? 700 : 400} ${px}px/1.1 ${f}">${h}</div><div lang="en" style="font:${f === 'Cav' ? 700 : 400} ${px * .62}px/1.15 ${f};opacity:.72;margin-top:12px">${e}</div></div><div class="abs" style="left:212px;top:10px;width:16px;height:16px;border-radius:50%;background:#6b4a2c"></div>`, `background:${['#fbf3dc', '#f7ead0', '#fdf7e8', '#f3e6cc'][i % 4]}`); });
  // zora: od crvenkastog obzora do dubokog plavog stropa, s rijetkim dugim oblacima; rubovi se spajaju
  let o = ''; const r = (s => () => (s = (s * 16807) % 2147483647) / 2147483647)(5); for (let i = 0; i < 9; i++) r(); for (let i = 0; i < 26; i++) { const y = 420 + r() * 420, x = r() * 1024, w = 120 + r() * 260, h = 5 + r() * 15, c = ['#ffd7a0', '#ffb487', '#f08f7c', '#c9748c'][Math.min(3, (1 - (y - 420) / 420) * 4 | 0)]; for (const q of [-1024, 0, 1024]) o += `<ellipse cx="${x + q}" cy="${y}" rx="${w}" ry="${h}" fill="${c}" opacity="${.22 + r() * .1}"/>`; }
  d('zora', 4, 3.6, 1024, `<svg width="1024" height="922" viewBox="0 0 1024 922" style="display:block"><defs><linearGradient id="zo" x2="0" y2="1"><stop offset="0" stop-color="#101a3c"/><stop offset=".3" stop-color="#1d2a5c"/><stop offset=".48" stop-color="#4a3f78"/><stop offset=".62" stop-color="#a5587a"/><stop offset=".76" stop-color="#e8806a"/><stop offset=".9" stop-color="#ffb877"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient><filter id="zf" x="-.2" y="-2" width="1.4" height="5"><feGaussianBlur stdDeviation="26 5"/></filter><filter id="zz" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9 .25" numOctaves="2" seed="4" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 .5 0 0 -.2"/></filter></defs><rect width="1024" height="922" fill="url(#zo)"/><g filter="url(#zf)">${o}</g><rect width="1024" height="922" filter="url(#zz)" opacity=".16"/></svg>`);
  d('bolje', 1.5, .13, 1100, `<div class="c abs" lang="en" style="inset:0;font:400 74px/1 Mar;letter-spacing:4px;color:#fff3dc;white-space:nowrap">It will get better</div>`);
  // golemi natpis iza auta: bijela boja i valjak, s curenjem
  const cur = [[262, 330, 70], [470, 342, 46], [905, 330, 96], [1210, 336, 38], [1445, 328, 82], [1780, 338, 58], [1915, 330, 40]].map(([x, y, l]) => `<path d="M${x} ${y}v${l}" stroke="#f4efe2" stroke-width="9" stroke-linecap="round"/>`).join('');
  d('minut', 6.2, 1.9, 2048, `<svg class="abs" style="inset:0" width="2048" height="628" viewBox="0 0 2048 628"><defs><filter id="va" x="-.03" y="-.1" width="1.06" height="1.2"><feTurbulence type="fractalNoise" baseFrequency=".035 .5" numOctaves="2" seed="6" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9" result="a"/><feTurbulence type="fractalNoise" baseFrequency=".02 .34" numOctaves="3" seed="2"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 -3.2 0 0 2.5" result="m"/><feComposite in="a" in2="m" operator="in"/></filter></defs><g filter="url(#va)" fill="#f4efe2" stroke="#f4efe2"><text x="1024" y="330" text-anchor="middle" font-family="Man" font-size="292" stroke-width="15" textLength="1930" lengthAdjust="spacingAndGlyphs">SAMO NA MINUT</text>${cur}</g><g filter="url(#va)"><text x="1950" y="540" text-anchor="end" font-family="Man" font-size="112" fill="#ff5a33" stroke="#ff5a33" stroke-width="5">just for a minute</text></g></svg>`);
  // zid za slikanje na otvorenju: sponzori bez kojih ništa ne ide
  const kol = 4, red = 7; let g = ''; for (let j = 0; j < red; j++) for (let i = 0; i < kol + 1; i++) { const [h, e] = SPONZORI[(i * 3 + j * 2) % SPONZORI.length], t = (i * 2 + j) % 3; g += `<div class="abs c" style="left:${(i - (j % 2) * .5) * 410}px;top:${18 + j * 174}px;width:410px;height:150px;white-space:nowrap"><div style="${[`font:400 41px/1 Mar`, `font:800 33px/1 Han;letter-spacing:-.5px;text-transform:uppercase`, `font:700 58px/.9 Cav`][t]};${t === 1 ? 'border:4px solid currentColor;padding:9px 15px;border-radius:5px' : ''}">${h}</div><div lang="en" style="font:500 21px/1 Han;margin-top:10px;opacity:.85">${e}</div></div>`; }
  d('presica', 3.0, 2.25, 1640, g, 'background:#b3200d;color:#fff4e2');
}
