import './blumen.js';

// Zeichnet die Pflanzen wie in der App: Jeder Teil wächst und schwingt für sich.
const { pflanzen, blueten } = window.BLUMEN;
for (const p of [...pflanzen, ...blueten])
  for (const t of p.t) {
    t.pfad = new Path2D();
    t.pfad.addPath(new Path2D(t.d), new DOMMatrix(t.m));
  }

const ruhig = matchMedia('(prefers-reduced-motion: reduce)');
const grenze = (x) => Math.min(1, Math.max(0, x));
const sanft = (x) => (1 - Math.cos(Math.PI * grenze(x))) / 2;
const teil = (x, a, b) => sanft((x - a) / (b - a));
const zahl = (hex) => [1, 3, 5].map((i) => parseInt(hex.substr(i, 2), 16));
const mische = (a, b, wie) => {
  if (wie <= 0) return a;
  const [x, y] = [zahl(a), zahl(b)];
  return `rgb(${x.map((v, i) => Math.round(v + (y[i] - v) * wie))})`;
};

/** Malt eine Pflanze in den Bereich [links, oben, rechts, unten]. Mit `sicht` muss nur dieser Teil der Höhe hineinpassen. */
function male(c, pflanze, [l, o, r, u], { wuchs, zeit, ton, getoent = 0, sicht }) {
  if (wuchs <= 0) return;
  const [bl, bo, br, bu] = pflanze.b;
  const mass = Math.min((r - l) / (br - bl), (u - o) / (sicht ?? bu - bo));
  c.save();
  c.translate((l + r) / 2, sicht ? u + (bu - bo - sicht) * mass : u);
  c.scale(mass, mass);
  c.translate(-(bl + br) / 2, -bu);
  for (const t of pflanze.t) {
    const da = sanft((wuchs - t.a) / 0.6);
    if (da <= 0.001) continue;
    c.save();
    c.translate(...t.f);
    c.rotate(Math.sin(zeit * 1.25 + t.a * 9) * (t.l ? 0.012 : 0.035));
    c.scale(da, da);
    c.translate(-t.f[0], -t.f[1]);
    c.fillStyle = ton ? mische(t.c, ton, getoent) : t.c;
    c.fill(t.pfad, t.e ? 'evenodd' : 'nonzero');
    c.restore();
  }
  c.restore();
}

const SICHT = [470, 385, 495, 515, 730];
const PHASEN = [
  ['#C6D3F4', '#E6ECFA', '#7F9CEB'],
  ['#F6CFE3', '#FBEAF3', '#EE88C2'],
  ['#CBE6C4', '#E7F3E2', '#6FBF7E'],
  ['#F7CFAB', '#FCE6D2', '#F2862F'],
  ['#EBCDB9', '#F5E6DA', '#C4622B'],
  ['#FEF4EC', '#FEF4EC', '#F6B5DB'],
];
const ENDE = [5, 13, 16, 25, 28]; // letzter Tag jeder Phase
const HALT = [3, 9.5, 14.5, 20.5, 26.5]; // hier steht der Punkt, während der Satz zur Phase zu lesen ist
const BLASS = ['#D5E0FA', '#F9D9EA', '#D8EDD4', '#FCE0C8', '#F0D6C6'];
const weg = document.querySelector('.weg');
const saetze = [...document.querySelectorAll('.saetze li')];
const boegen = [...document.querySelectorAll('.bogen')];
const punkt = document.querySelector('.punkt');
const tagText = document.getElementById('tag');
const scheibe = document.querySelector('.scheibe');
const LETZTER = saetze.length - 1;
const phaseVon = (tag) => ENDE.findIndex((e) => tag < e);
let stelle = 0; // welcher Satz, 0 bis LETZTER
let tag = 6; // vergangene Tage im Zyklus, 0 bis 28
const anteile = [0, 1, 0, 0, 0, 0]; // wie deutlich jedes Blumenbild gerade zu sehen ist
const glanz = [0, 1, 0, 0, 0]; // wie kräftig jeder Bogen im Kreis leuchtet

/** Wo die Geschichte steht. Jeder Satz bleibt eine Weile stehen. */
function ziel() {
  const { top, height } = weg.getBoundingClientRect();
  const x = grenze(-top / (height - innerHeight)) * (LETZTER + 0.5);
  const von = Math.min(LETZTER, Math.floor(x));
  return von === LETZTER ? von : von + sanft((x - von - 0.35) / 0.65);
}

/** Am Anfang und am Ende wandert der Punkt von selbst, dazwischen folgt er dem Scrollen. */
function wandere(dt) {
  if (stelle < 1.5 || stelle > LETZTER - 0.5) {
    if (!ruhig.matches) tag = (tag + dt * 0.7) % 28;
    return;
  }
  const s = Math.min(4, Math.max(0, stelle - 2)), i = Math.min(3, Math.floor(s));
  const hin = HALT[i] + (HALT[i + 1] - HALT[i]) * (s - i);
  const weit = ((hin - tag + 42) % 28) - 14; // der kürzere Weg um den Kreis
  tag = (tag + weit * (ruhig.matches ? 1 : 1 - Math.exp(-dt * 3)) + 28) % 28;
}

const zwischen = document.createElement('canvas');
const zc = zwischen.getContext('2d');

const szenen = {
  daten(c, w, h, zeit, alter) {
    // Um 90 Grad nach links gedreht: Die Ranke fährt vom rechten Rand herein und füllt die ganze Höhe.
    const [l, o, r] = ranke.b;
    const da = ruhig.matches ? 1 : 1 - (1 - grenze(alter / 3)) ** 3;
    const mass = (h * 0.94) / (r - l);
    c.save();
    c.translate((1 - da) * w + 12, h * 0.97);
    c.rotate(-Math.PI / 2);
    c.scale(mass, mass);
    c.translate(-l, -o);
    c.fillStyle = '#2B50E5';
    c.fill(ranke.stiel);
    for (const { pfad, f: [x, y], w: weit, p, rosa } of ranke.blaetter) {
      c.save();
      c.translate(x, y);
      c.rotate(weit * Math.sin(zeit * 1.5 + p));
      c.translate(-x, -y);
      c.fillStyle = rosa ? '#F6B5DB' : '#2B50E5';
      c.fill(pfad);
      c.restore();
    }
    c.restore();
  },
  phasen(c, w, h, zeit, alter, dt, leinwand) {
    const hin = ziel();
    stelle = ruhig.matches ? Math.round(hin) : stelle + (hin - stelle) * (1 - Math.exp(-dt * 5));
    if (Math.abs(hin - stelle) < 0.0005) stelle = hin;
    wandere(dt);

    const phase = phaseVon(tag), winkel = (tag / 28) * 2 * Math.PI;
    punkt.setAttribute('cx', 120 + 80 * Math.sin(winkel));
    punkt.setAttribute('cy', 120 - 80 * Math.cos(winkel));
    tagText.textContent = Math.floor(tag) + 1;
    saetze.forEach((satz, i) => {
      const da = 1 - sanft(Math.abs(stelle - i) / 0.42);
      satz.style.opacity = da;
      satz.style.visibility = da < 0.01 ? 'hidden' : 'visible';
    });

    // Farbe und Blumen blenden langsam ineinander.
    const jetzt = stelle > LETZTER - 0.5 ? 5 : phase;
    const tempo = ruhig.matches ? 1 : 1 - Math.exp(-dt * 1.3);
    anteile.forEach((a, i) => (anteile[i] = a + ((i === jetzt ? 1 : 0) - a) * tempo));
    boegen.forEach((b, i) => {
      glanz[i] += ((i === phase ? 1 : 0) - glanz[i]) * tempo;
      b.setAttribute('stroke', mische(BLASS[i], PHASEN[i][2], glanz[i]));
    });
    const misch = (k) => 'rgb(' + [0, 1, 2].map((n) =>
      Math.round(anteile.reduce((s, a, i) => s + a * zahl(PHASEN[i][k])[n], 0))) + ')';
    const g = c.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, misch(0));
    g.addColorStop(1, misch(1));
    c.fillStyle = g;
    c.fillRect(0, 0, w, h);

    const breit = innerWidth > 900, dichte = leinwand.width / w;
    const feld = breit ? [w * 0.4, h * 0.02, w * 1.06, h] : [-w * 0.1, h * 0.42, w * 1.1, h];
    const wuchs = ruhig.matches ? 1 : grenze(alter / 3.4);
    if (zwischen.width !== leinwand.width || zwischen.height !== leinwand.height)
      [zwischen.width, zwischen.height] = [leinwand.width, leinwand.height];
    anteile.forEach((a, i) => {
      if (a < 0.01) return;
      zc.setTransform(dichte, 0, 0, dichte, 0, 0);
      zc.clearRect(0, 0, w, h);
      if (i === 5) kranz(zc, zeit);
      else male(zc, pflanzen[i], feld, { wuchs, zeit: zeit * 0.7, sicht: SICHT[i] });
      c.globalAlpha = a * (i === 5 ? 0.9 : 0.5);
      c.drawImage(zwischen, 0, 0, w, h);
      c.globalAlpha = 1;
    });
  },
};

/** Aus jeder Phase eine Blüte, als Kranz hinter dem Zykluskreis. */
function kranz(c, zeit) {
  const radius = scheibe.offsetWidth * 0.76;
  c.save();
  c.translate(scheibe.offsetLeft, scheibe.offsetTop);
  blueten.forEach((b, i) => {
    c.save();
    c.rotate(zeit * 0.08 + (i * 2 * Math.PI) / 5);
    male(c, b, [-radius * 0.43, -radius, radius * 0.43, -radius * 0.4], { wuchs: 1, zeit });
    c.restore();
  });
  c.restore();
}

// Die Ranke auf dunklem Grund: Der Stiel steht still, jedes Blatt schwingt um seinen Ansatz.
const ranke = {
  b: window.BLUMEN.ranke.b,
  stiel: new Path2D(window.BLUMEN.ranke.stiel),
  blaetter: window.BLUMEN.ranke.blaetter.map((b) => ({ ...b, pfad: new Path2D(b.d) })),
};

for (const leinwand of document.querySelectorAll('canvas')) {
  const c = leinwand.getContext('2d');
  const zeichne = szenen[leinwand.dataset.blume];
  let sichtbar = false, laeuft = false, alter = 0, zuletzt = 0;
  const bild = (jetzt) => {
    if (!sichtbar) return (laeuft = false);
    const dt = Math.min(0.05, (jetzt - zuletzt) / 1000);
    zuletzt = jetzt;
    alter += dt;
    const dichte = Math.min(2, devicePixelRatio || 1);
    const w = leinwand.clientWidth, h = leinwand.clientHeight;
    const [pw, ph] = [Math.round(w * dichte), Math.round(h * dichte)];
    if (leinwand.width !== pw || leinwand.height !== ph) [leinwand.width, leinwand.height] = [pw, ph];
    c.setTransform(dichte, 0, 0, dichte, 0, 0);
    c.clearRect(0, 0, w, h);
    zeichne(c, w, h, ruhig.matches ? 0 : jetzt / 1000, alter, dt, leinwand);
    requestAnimationFrame(bild);
  };
  new IntersectionObserver(([e]) => {
    sichtbar = e.isIntersecting;
    if (!sichtbar || laeuft) return;
    laeuft = true;
    zuletzt = performance.now();
    requestAnimationFrame(bild);
  }, { threshold: { daten: 0.25 }[leinwand.dataset.blume] ?? 0 }).observe(leinwand);
}

// Karussell: wischen, Pfeile auf der Seite oder Pfeiltasten.
const karussell = document.querySelector('.karussell');
const pfeile = [...document.querySelectorAll('.pfeile button')];
const blaettere = (richtung) => {
  const [a, b] = karussell.children;
  karussell.scrollBy({ left: richtung * (b.offsetLeft - a.offsetLeft), behavior: ruhig.matches ? 'auto' : 'smooth' });
};
const pruefe = () => {
  const { scrollLeft, scrollWidth, clientWidth } = karussell;
  pfeile[0].disabled = scrollLeft < 8;
  pfeile[1].disabled = scrollLeft > scrollWidth - clientWidth - 8;
};
pfeile.forEach((p) => p.addEventListener('click', () => blaettere(+p.dataset.weg)));
karussell.addEventListener('keydown', (e) => {
  const richtung = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
  if (!richtung) return;
  e.preventDefault();
  blaettere(richtung);
});
karussell.addEventListener('scroll', pruefe, { passive: true });
addEventListener('resize', pruefe);
pruefe();
