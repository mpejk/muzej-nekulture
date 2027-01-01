// Popis uzvanika na otvorenju: ispis iz ureda po kojem se pet dana šaralo kemijskom i markerom
const R = [ // ime, napomena, isto na engleskom, stigao, posebno
  ['Direktorica', 'dolazi zadnja, da se vidi da je zauzeta', 'The director · arrives last, so everyone can see she’s busy', 1],
  ['Muž od direktorice', 'NE PITATI ga što misli o izložbi', 'The director’s husband · do NOT ask what he thinks of the show', 1, 'm'],
  ['Kritičar', 'što dalje od kritičarke', 'The critic (him) · as far from the other critic as possible', 1],
  ['Kritičarka', 'što dalje od kritičara. I od njegove nove', 'The critic (her) · as far from him as possible. And from his new one', 1],
  ['Gradski ured, 6 osoba', 'došlo ih 11. I jedu kao 20', 'City office, 6 people · 11 came. They eat like 20', 1, 'r'],
  ['Ministar', 'ne dolazi, ali ga svi trebamo pozdraviti', 'The minister · not coming, but we must all say hello to him', 0],
  ['Umjetnik', 'nema mjesta, neka čeka vani', 'The artist · no room, he can wait outside', 0, 'x'],
  ['Sponzor (pločice)', 'ne spominjati pločice. On hoće sam', 'The sponsor (tiles) · don’t mention tiles. He will', 1, 'm'],
  ['„Ja sam s njim”', 's KOJIM??', '“I’m with him” · with WHOM??', 4, 'r'],
  ['Ona što je uvijek tu', 'nitko je nije zvao, nitko ne zna kako se zove', 'The one who’s always here · nobody invited her, nobody knows her name', 1],
  ['Njezin pas', 'jedini je pogledao izložbu', 'Her dog · the only one who looked at the show', 1],
  ['Čovjek s vrećicom', 'pripaziti na kanape. Nosi doma', 'The man with the carrier bag · watch the canapés. He takes them home', 1, 'm'],
  ['Šefova nećakinja', '„nešto sa slikama”, naći joj posao', 'The boss’s niece · “something with pictures”, find her a job', 1],
  ['Kolegica iz drugog muzeja', 'smješka se. Oprez!', 'A colleague from another museum · she’s smiling. Careful!', 1],
];
export default (d, N) => {
  let s = 7; const g = () => (s = (s * 16807) % 2147483647) / 2147483647, k = (a, b) => a + (b - a) * g();
  const kv = (b = '#1d3fae') => `<svg width="58" height="50" viewBox="0 0 58 50" style="position:absolute;right:${k(2, 12).toFixed(0)}px;top:${k(6, 20).toFixed(0)}px;transform:rotate(${k(-9, 9).toFixed(0)}deg);overflow:visible"><path d="M6 ${k(24, 30).toFixed(0)}q8 4 13 ${k(14, 18).toFixed(0)}q10 -26 ${k(30, 42).toFixed(0)} -40" fill="none" stroke="${b}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  const red = (r, i) => { const [ime, nap, en, st, p] = r, m = p === 'm'; return `<div style="display:grid;grid-template-columns:62px 1fr 108px;border-bottom:2px solid #8d8d8d;${i % 2 ? 'background:#e9eef4' : ''};position:relative;height:93px;overflow:hidden">
    <div style="font:500 27px/1 Han;color:#666;padding:19px 0 0 12px;border-right:2px solid #b5b5b5">${i + 1}.</div>
    <div style="padding:7px 12px 0 18px;border-right:2px solid #b5b5b5;position:relative"><div style="display:flex;align-items:baseline;gap:24px;white-space:nowrap"><span style="font:700 36px/1.15 Han;${m ? 'background:linear-gradient(transparent 12%,#ffe94a 12% 88%,transparent 88%);padding:0 8px;margin-left:-8px' : ''}">${ime}</span><span style="font:700 ${nap.length > 36 ? 36 : nap.length < 12 ? 50 : 41}px/.9 Cav;color:${p === 'r' || p === 'x' ? '#c3170f' : '#1d3fae'};transform:rotate(${k(-1.6, .6).toFixed(1)}deg)">${nap}</span></div><div lang="en" style="font:500 21px/1.2 Han;color:#555;margin-top:3px;white-space:nowrap">${en}</div>
    ${p === 'x' ? '<svg width="170" height="56" style="position:absolute;left:10px;top:0;overflow:visible"><path d="M4 32q50 -20 90 -8t62 -6M8 20q60 20 120 10l26 -4M4 40q70 -24 150 -20" fill="none" stroke="#c3170f" stroke-width="6" stroke-linecap="round"/></svg>' : ''}</div>
    <div style="position:relative">${st === 4 ? [0, 1, 2, 3].map(j => `<div style="position:absolute;right:${6 + (j % 2) * 42}px;top:${(j >> 1) * 34 - 4}px;width:58px;height:50px">${kv('#c3170f')}</div>`).join('') : st ? kv() : `<div style="font:700 50px/1 Cav;color:#c3170f;padding:6px 0 0 30px;font-size:70px">–</div>`}</div></div>`; };
  d('popis', .62, .9, 1240, `<div style="padding:112px 62px 0 74px;color:#191714">
    <div style="display:flex;justify-content:space-between;align-items:flex-start"><div><div style="font:700 74px/.95 Han;letter-spacing:-1px">POPIS UZVANIKA</div><div lang="en" style="font:500 34px/1.2 Han;color:#555;margin-top:6px">Guest list</div></div><div style="font:500 23px/1.35 Cou;text-align:right;padding-top:6px;color:#444">popis_KONAČNI_v7<br>_zadnji_OVAJ_(2).xls<br>str. 1 od 1</div></div>
    <div style="display:grid;grid-template-columns:62px 1fr 108px;margin-top:20px;background:#2c3e50;color:#fff;font:600 23px/1 Han"><div style="padding:13px 0 13px 12px">Br.</div><div style="padding:13px 18px">Ime i napomena</div><div style="padding:13px 0 13px 8px">Stigao</div></div>
    <div style="border:2px solid #8d8d8d;border-top:0">${R.map(red).join('')}</div>
    <div style="position:relative;margin-top:18px;height:124px"><span style="font:700 92px/1 Cav;color:#c3170f;display:inline-block;transform:rotate(-2deg);white-space:nowrap">VI: nema vas. Gledali smo dvaput.</span><div lang="en" style="font:600 27px/1 Han;color:#c3170f;margin-top:2px">YOU: not here. We checked twice.</div></div></div>
    <svg width="1240" height="1800" style="position:absolute;inset:0;pointer-events:none"><g fill="none" stroke="#8a5a2b" opacity=".34"><circle cx="1010" cy="1440" r="118" stroke-width="13" stroke-dasharray="520 30 110 20"/><circle cx="1013" cy="1437" r="107" stroke-width="4" opacity=".6"/></g><path d="M0 905L1240 893" stroke="#000" opacity=".09" stroke-width="5"/><path d="M0 911L1240 899" stroke="#fff" opacity=".8" stroke-width="5"/></svg>
    <div class="abs" style="left:420px;top:190px;transform:rotate(-5deg);border:6px solid #c3170f;border-radius:10px;color:#c3170f;font:700 31px/1 Bar;letter-spacing:3px;padding:10px 18px;opacity:.82">SAMO ZA ORGANIZATORE</div>`, 'background:linear-gradient(160deg,#fff,#f6f4ec)');
};
