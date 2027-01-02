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
const SPONZORI = [['Veza i poznanstvo', 'Friends in High Places'], ['Preko reda d.o.o.', 'Queue Jump Ltd'], ['Znaš ti tko sam ja', 'Do You Know Who I Am'], ['Bratić iz općine', 'A Cousin at City Hall'], ['Besplatno vino', 'Free Wine'], ['Samo nešto pitam', 'Just a Quick Question'], ['Evo me za 5 minuta', 'Be There in 5 Minutes']];
export function sutra(d) {
  KARTICE.forEach(([h, e], i) => { const [f, k, b] = RUKE[i % 6], px = (h.length < 30 ? 50 : h.length < 46 ? 44 : 38) * k; d('l/' + i, .22, .15, 440, `<div class="abs c" style="inset:30px 22px 14px;text-wrap:balance;color:${b}"><div style="font:${f === 'Cav' ? 700 : 400} ${px}px/1.1 ${f}">${h}</div><div lang="en" style="font:${f === 'Cav' ? 700 : 400} ${px * .62}px/1.15 ${f};opacity:.72;margin-top:12px">${e}</div></div><div class="abs" style="left:212px;top:10px;width:16px;height:16px;border-radius:50%;background:#6b4a2c"></div>`, `background:${['#fbf3dc', '#f7ead0', '#fdf7e8', '#f3e6cc'][i % 4]}`); });
  // zora: od crvenkastog obzora do dubokog plavog stropa, s rijetkim dugim oblacima; rubovi se spajaju
  let o = ''; const r = (s => () => (s = (s * 16807) % 2147483647) / 2147483647)(5); for (let i = 0; i < 9; i++) r(); for (let i = 0; i < 26; i++) { const y = 420 + r() * 420, x = r() * 1024, w = 120 + r() * 260, h = 5 + r() * 15, c = ['#ffd7a0', '#ffb487', '#f08f7c', '#c9748c'][Math.min(3, (1 - (y - 420) / 420) * 4 | 0)]; for (const q of [-1024, 0, 1024]) o += `<ellipse cx="${x + q}" cy="${y}" rx="${w}" ry="${h}" fill="${c}" opacity="${.22 + r() * .1}"/>`; }
  d('zora', 4, 3.6, 1024, `<svg width="1024" height="922" viewBox="0 0 1024 922" style="display:block"><defs><linearGradient id="zo" x2="0" y2="1"><stop offset="0" stop-color="#101a3c"/><stop offset=".3" stop-color="#1d2a5c"/><stop offset=".48" stop-color="#4a3f78"/><stop offset=".62" stop-color="#a5587a"/><stop offset=".76" stop-color="#e8806a"/><stop offset=".9" stop-color="#ffb877"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient><filter id="zf" x="-.2" y="-2" width="1.4" height="5"><feGaussianBlur stdDeviation="26 5"/></filter><filter id="zz" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9 .25" numOctaves="2" seed="4" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 .5 0 0 -.2"/></filter></defs><rect width="1024" height="922" fill="url(#zo)"/><g filter="url(#zf)">${o}</g><rect width="1024" height="922" filter="url(#zz)" opacity=".16"/></svg>`);
  d('bolje', 2.7, .34, 1620, `<div class="c abs" style="inset:0;color:#fff3dc;white-space:nowrap"><div style="font:400 82px/1 Mar">Svaka žarulja je jedna pristojna gesta.</div><div lang="en" style="font:500 52px/1 Han;opacity:.85;margin-top:18px">Each bulb is one act of good manners.</div></div>`);
  // neon iznad ulaza, iza auta: cijevi su odmaknute od zida, a sjaj je poseban sloj na samom zidu
  const neon = (m, X, Y, f) => [['SAMO NA', 0, -.2, .98, '#ff2f92', '#ffc2de'], ['MINUT', 0, .77, 1.22, '#1fd6ff', '#d2f7ff'], ['JUST FOR A MINUTE', 0, 1.14, .25, '#ffae2b', '#ffe9bf']].map(([t, x, y, v, b, s]) => f(t, X + x * m, Y + y * m, v * m, b, s)).join('');
  { const m = 2048 / 4.8, W = 2048, H = Math.round(m * 2.6); d('minut', 4.8, 2.6, W, `<svg class="abs" style="inset:0" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><defs><filter id="ns" x="-.1" y="-.2" width="1.2" height="1.4"><feGaussianBlur stdDeviation="7"/></filter></defs>${neon(m, W / 2, H / 2 - m * .02, (t, x, y, v, b, s) => { const a = `x="${x}" y="${y}" text-anchor="middle" font-family="Neo" font-size="${v}"`; return `<text ${a} fill="${b}" stroke="${b}" stroke-width="10" opacity=".75" filter="url(#ns)">${t}</text><text ${a} fill="${b}" stroke="${b}" stroke-width="${v * .004}">${t}</text><text ${a} fill="${s}" opacity=".38">${t}</text>`; })}</svg>`); }
  { const m = 1280 / 6.6, W = 1280, H = Math.round(m * 4); d('minutsjaj', 6.6, 4, W, `<svg class="abs" style="inset:0" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><defs>${[9, 26, 62].map((q, i) => `<filter id="nb${i}" filterUnits="userSpaceOnUse" x="0" y="0" width="${W}" height="${H}"><feGaussianBlur stdDeviation="${q}"/></filter>`).join('')}</defs>${[2, 1, 0].map(i => neon(m, W / 2, H / 2 - m * .02, (t, x, y, v, b) => `<text x="${x}" y="${y}" text-anchor="middle" font-family="Neo" font-size="${v}" fill="${b}" stroke="${b}" stroke-width="${[6, 14, 24][i]}" opacity="${[.55, .6, .62][i]}" filter="url(#nb${i})">${t}</text>`)).join('')}</svg>`); }
  // zid za slikanje na otvorenju: sponzori bez kojih ništa ne ide
  const kol = 4, red = 7; let g = ''; for (let j = 0; j < red; j++) for (let i = 0; i < kol + 1; i++) { const [h, e] = SPONZORI[(i * 3 + j * 2) % SPONZORI.length], t = (i * 2 + j) % 3; g += `<div class="abs c" style="left:${(i - (j % 2) * .5) * 410}px;top:${18 + j * 174}px;width:410px;height:150px;white-space:nowrap"><div style="${[`font:400 41px/1 Mar`, `font:800 33px/1 Han;letter-spacing:-.5px;text-transform:uppercase`, `font:700 58px/.9 Cav`][t]};${t === 1 ? 'border:4px solid currentColor;padding:9px 15px;border-radius:5px' : ''}">${h}</div><div lang="en" style="font:500 21px/1 Han;margin-top:10px;opacity:.85">${e}</div></div>`; }
  d('presica', 3.0, 2.25, 1640, g, 'background:#b3200d;color:#fff4e2');
}
