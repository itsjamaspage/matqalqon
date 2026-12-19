// ===== direct manipulation: drag handles + curve layers for every scene =====
import { SC } from './scenes.js';
const ext = (key, o) => { const s = SC[key], i0 = s.init, u0 = s.update;
  if (o.params) s.params = s.params.concat(o.params);
  if (o.init) s.init = function (K, P) { i0.call(this, K, P); o.init.call(this, K, P); };
  if (o.update) s.update = function (K, P) { u0.call(this, K, P); o.update.call(this, K, P); };
  if (o.post) s.post = o.post; if (o.read) { const r0 = s.read; s.read = function (P) { return r0.call(this, P).concat(o.read.call(this, P)); }; } };
const Wl = (uz, ru, en) => ({ uz, ru, en });
const hx = (K, d, f) => ({ plane: () => K.planeZ(d), map: f });          // drag inside a vertical plane z = d
const hy = (K, o, f) => ({ plane: () => K.planeY(o.position.y), map: f }); // drag on the horizontal plane through the object
const scr = (...a) => ({ screen: a.map(([k, axis, per]) => ({ k, axis, per })) });
const ang = (a, cur) => { a = a / deg; while (a < 0) a += 360; return a; };

// z snaps to tenths, so the readouts stay exact (√13, π/4 …)
const snap = v => Math.round(v * 10) / 10;
ext('complex', { init(K) { this.zDot.scale.setScalar(1.4); K.handle(this.zDot, { plane: () => K.planeY(0), map: q => ({ a: snap(q.x / this.u), b: snap(-q.z / this.u) }) });
  this.w2D.scale.setScalar(1.4); K.handle(this.w2D, { plane: () => K.planeY(0), map: q => ({ c: snap(q.x / this.u), dd: snap(-q.z / this.u) }) }); } });   // z₂ in step 1.1.3

ext('seq', { init(K) { this.eH = K.knob(COL.teal, hx(K, 0, q => ({ e: q.y / this.sy - this.L }))); this.nH = K.knob(COL.dark, hx(K, 0, q => ({ N: (q.x - this.x0) / this.sx })), .1); },
  update(K, p) { this.eH.visible = this.conv; if (this.conv) this.eH.position.copy(K.P(this.x0 + 8.35, (this.L + p.e) * this.sy)); this.nH.position.copy(K.P(this.x0 + p.N * this.sx, this.lo * this.sy - .2)); } });

ext('remark', { init(K) { [this.a1, this.a2].forEach(m => { m.scale.setScalar(1.3); K.handle(m, hx(K, 0, q => ({ x: Math.abs(q.x) }))); }); this.b1.scale.setScalar(1.3); K.handle(this.b1, hx(K, this.d, q => ({ x: q.x }))); },
  post(K) { K.byDepth([{ name: 'sin x / x', color: '#13a58a', d: 0 }, { name: '(1 + x)^(1/x)', color: '#7c5cff', d: this.d }], 1); } });

ext('infsmall', { init(K) { this.track = K.line([K.P(-3, -3.75), K.P(3, -3.75)], COL.grey); this.zk = K.knob(COL.dark, hx(K, 0, q => ({ s: (q.x + 3) / 6 })), .12); this.zl = K.label('', 'pt'); this.zl.userData.global = true; this.track.userData.global = true; },
  update(K, p) { this.zk.position.copy(K.P(-3 + 6 * p.s, -3.75)); this.zl.position.copy(K.P(-3 + 6 * p.s, -4.1)); this.zl.userData.set('🔍');
    // keep the curve names from piling up on each other
    const ys = this.lb.map((l, i) => ({ l, y: l.position.y, i })).sort((a, b) => a.y - b.y);
    for (let i = 1; i < ys.length; i++) if (ys[i].y - ys[i - 1].y < .3) ys[i].y = ys[i - 1].y + .3;
    ys.forEach(o => { o.l.position.y = o.y; o.l.position.x = 3.35; }); },
  post(K) { const c = ['#2b3345', '#13a58a', '#ff8a3d', '#7c5cff', '#2f80ed', '#e5487f'];
    K.byDepth(this.F.map(([, , n], i) => ({ name: tr(n), color: c[i], d: -i * .35 })), .15, true); } });

ext('cont', { init(K) { this.L.scale.setScalar(1.3); this.R.scale.setScalar(1.3);
  K.handle(this.L, hx(K, 0, q => ({ d: 1 - q.x }))); K.handle(this.R, hx(K, 0, q => ({ d: q.x - 1 }))); } });

ext('deriv', { init(K) { this.A.scale.setScalar(1.3); this.B.scale.setScalar(1.3);
  K.handle(this.A, hx(K, 0, q => ({ x0: q.x }))); K.handle(this.B, hx(K, 0, (q, p) => ({ h: q.x - p.x0 }))); K.handle(this.D, hx(K, this.d, q => ({ x0: q.x }))); },
  post(K) { K.byDepth([{ name: 'f(x)', color: '#13a58a', d: 0 }, { name: "f′(x)", color: '#2f80ed', d: this.d }], .5); } });

ext('lagrange', { init(K) { this.A.scale.setScalar(1.3); this.B.scale.setScalar(1.3); K.handle(this.A, hx(K, 0, q => ({ a: q.x }))); K.handle(this.B, hx(K, 0, q => ({ b: q.x }))); } });

ext('lhopital', { init(K) { this.Q.scale.setScalar(1.3); K.handle(this.Q, hx(K, 0, q => ({ t: (Math.exp(Math.max(q.x, 0) / 1.6) - 1) / 2 }))); },
  post(K) { K.byDepth([{ name: '(g(t), f(t))', color: '#13a58a', d: 0 }, { name: 'f(t), g(t)', color: '#ff8a3d', d: this.d }], .5); } });

ext('study', { init(K) { this.dots.forEach((m, i) => { m.scale.setScalar(1.2); K.handle(m, hx(K, this.L[i][2], q => ({ x: q.x }))); }); },
  post(K) { K.byDepth([{ name: 'f', color: '#13a58a', d: 0 }, { name: "f′", color: '#ff8a3d', d: -2.4 }, { name: "f″", color: '#7c5cff', d: -4.8 }], .4); } });

ext('interp', { init(K) { this.pts.forEach((m, i) => K.handle(m, hx(K, 0, q => ({ ['y' + i]: q.y })))); },
  post(K) { const c = ['#13a58a', '#ff8a3d', '#7c5cff', '#2f80ed', '#e5487f'];
    K.byDepth([{ name: 'L(x)', color: c[0], d: 0 }].concat([0, 1, 2, 3].map(i => ({ name: 'y' + '₀₁₂₃'[i] + '·ℓ' + '₀₁₂₃'[i], color: c[i + 1], d: -1 - i * .9 }))), .3); } });

ext('antider', { init(K) { this.fp.scale.setScalar(1.4); K.handle(this.fp, hx(K, 2.2, q => ({ x: q.x }))); this.cH = K.knob(COL.teal, scr(['C', 'y', .012])); },
  update(K, p) { this.cH.position.copy(K.P(-2.2, aF(-2.2) + p.C, -p.C * this.zs)); } });

ext('partial', { init(K) { this.kx = K.knob(COL.teal, hx(K, 0, q => ({ x: q.x })), .11); },
  update(K, p) { this.kx.position.copy(K.P(p.x, clamp(pf1(p.x) + pf2(p.x), -3, 3) + .15, .1)); },
  post(K) { K.byDepth([{ name: '1 / (x² − 1)', color: '#13a58a', d: 0 }, { name: '½ / (x − 1)', color: '#ff8a3d', d: -1.8 }, { name: '−½ / (x + 1)', color: '#7c5cff', d: -3.6 }], .4); } });

ext('trig', { init(K) { this.pt.scale.setScalar(1.4); this.wp.scale.setScalar(1.4);
  K.handle(this.pt, hx(K, 0, (q, p) => { let a = Math.atan2(q.y, q.x - this.cx); if (a < 0) a += 2 * Math.PI; const turn = Math.floor(p.th / (2 * Math.PI)); return { th: a + 2 * Math.PI * turn }; }));
  K.handle(this.wp, hx(K, 0, q => ({ th: q.x / this.sx }))); },
  post(K) { K.byDepth([{ name: 'sin x', color: '#13a58a', d: 0 }, { name: 'sin²x', color: '#ff8a3d', d: this.d }], .5); } });

ext('riemann', { init(K) { this.nk = K.knob(COL.org, scr(['n', 'x', .12])); this.nl = K.label('n ↔', 'pt org'); },
  update(K, p) { this.nk.position.copy(K.P(6.5, 3.1, .6)); this.nl.position.copy(K.P(6.5, 3.45, .6)); } });

ext('improper', { init(K) { this.bk = K.knob(COL.dark, hx(K, .45, q => ({ b: q.x / this.sx })), .12); this.pk = K.knob(COL.teal, scr(['p', 'x', .01])); this.pl = K.label('p ↔', 'pt teal'); },
  update(K, p) { this.bk.position.copy(K.P(p.b * this.sx, 1.1 * this.sy, .45)); this.pk.position.copy(K.P(this.sx, this.sy + .35, .45)); this.pl.position.copy(K.P(this.sx, this.sy + .7, .45)); } });

ext('revolve', { init(K) { this.ak = K.knob(COL.org, { plane: () => K.planeX(RV[this.p_k || 0][2]), map: q => ({ a: ang(Math.atan2(q.y, -q.z)) }) }); },
  update(K, p) { this.p_k = p.k; const [f, , b] = RV[p.k], A = p.a * deg, r = f(b); this.ak.position.copy(K.V(b, r * Math.cos(A), r * Math.sin(A))); } });

ext('series', { init(K) { this.Nk = K.knob(COL.dark, hx(K, .5, q => ({ N: q.x / (8.4 / 40) })), .12); },
  update(K, p) { this.Nk.position.copy(this.top.position).add(K.P(0, -.35, 0)); } });

ext('taylor', { init(K) { this.dot.scale.setScalar(1.3); K.handle(this.dot, hx(K, 0, q => ({ x: q.x }))); this.Nk = K.knob(COL.teal, scr(['N', 'x', .06])); this.Nl = K.label('N ↔', 'pt teal'); },
  update(K, p) { this.Nk.position.copy(K.P(5.4, 3.1)); this.Nl.position.copy(K.P(5.4, 3.45)); },
  post(K) { const Lf = K.layer('f(x)', '#2b3345'); Lf.add(this.f); const Lp = K.layer('P_N(x)', '#13a58a'); Lp.add(this.P, this.dot, this.dl);
    const Lg = K.layer(tr(Wl('oldingi Pₙ', 'прежние Pₙ', 'earlier Pₙ')), '#7c5cff'); this.ghost.forEach(g => Lg.add(g)); Lg.add(this.band); } });

ext('fourier', { init(K) { this.Nk = K.knob(COL.teal, scr(['N', 'x', .06])); this.Nl = K.label('N ↔', 'pt teal'); },
  update(K, p) { this.Nk.position.copy(K.P(2 * Math.PI * this.sx + .5, 1.6)); this.Nl.position.copy(K.P(2 * Math.PI * this.sx + .5, 1.95)); },
  post(K) { K.byDepth([{ name: 'S_N', color: '#13a58a', d: 0 }].concat([0, 1, 2, 3, 4, 5, 6, 7].map(j => ({ name: 'n = ' + (2 * j + 1), color: '#ff8a3d', d: -.7 * (j + 1) }))), .3); } });

ext('surface2', { init(K) { this.b.scale.setScalar(1.3); K.handle(this.b, hy(K, this.b, (q, p) => { const x = q.x, y = -q.z; return x > .02 ? { d: Math.hypot(x, y), m: y / x } : { d: Math.hypot(x, y) }; })); } });

ext('partial2', { init(K) { this.P0.scale.setScalar(1.3); K.handle(this.P0, hy(K, this.P0, q => ({ x0: q.x, y0: -q.z }))); } });

ext('tangentplane', { init(K) { this.P0.scale.setScalar(1.3); K.handle(this.P0, hy(K, this.P0, q => ({ x0: q.x, y0: -q.z }))); this.Dk = K.knob(COL.org, scr(['D', 'x', .006]), .11); },
  update(K, p) { this.Dk.position.copy(K.V(p.x0 + p.D, p.y0 + p.D, f53(p.x0 + p.D, p.y0 + p.D) + .25)); } });

ext('extrema', {
  params: [{ k: 'px', l: W('nuqta x', 'точка x', 'point x'), min: -2.4, max: 2.4, step: .01, v: .6, show: p => p.k < 4 }, { k: 'py', l: W('nuqta y', 'точка y', 'point y'), min: -2.4, max: 2.4, step: .01, v: -.4, show: p => p.k < 4 }],
  init(K) { this.pr = K.sphere(.12, COL.pur); K.handle(this.pr, hy(K, this.pr, q => ({ px: q.x, py: -q.z }))); this.prl = K.label('', 'pt pur');
    this.cm.scale.setScalar(1.2); K.handle(this.cm, hy(K, this.cm, q => ({ c: q.x - q.z }))); },
  update(K, p) { const e = E54[p.k], r = e.r || [-2.5, 2.5], x = clamp(p.px, r[0], r[1]), y = clamp(p.py, r[0], r[1]), z = e.f(x, y);
    this.pr.visible = this.prl.visible = p.k < 4; this.pr.position.copy(K.V(x, y, z)); this.prl.position.copy(K.V(x, y, z + .35)); this.prl.userData.set('z = ' + F(z, 2)); },
  read(p) { if (p.k === 4) return []; const f = E54[p.k].f, x = p.px, y = p.py, h = 1e-4, k = p.k === 3 ? 1 / .3 : 1;
    return [[W('nuqtada z', 'z в точке', 'z at point'), F(f(x, y) * k, 3), null], ['∂z/∂x', F((f(x + h, y) - f(x - h, y)) / (2 * h) * k, 3), null], ['∂z/∂y', F((f(x, y + h) - f(x, y - h)) / (2 * h) * k, 3), null]]; } });

ext('gd', {
  params: [{ k: 'sx', l: W('boshlanish x', 'старт x', 'start x'), min: -3.2, max: 3.2, step: .01, v: -2.6 }, { k: 'sy', l: W('boshlanish y', 'старт y', 'start y'), min: -2.2, max: 2.2, step: .01, v: 1.4 }],
  init(K) { this.st = K.sphere(.13, COL.dark); K.handle(this.st, hy(K, this.st, q => ({ sx: q.x, sy: -q.z }))); this.stl = K.label(tr(W('start', 'старт', 'start')), 'pt'); },
  update(K, p) { this.st.position.copy(K.V(p.sx, p.sy, g55(p.sx, p.sy) + .08)); this.stl.position.copy(K.V(p.sx, p.sy, g55(p.sx, p.sy) + .45)); } });

ext('double', { init(K) { this.nk = K.knob(COL.org, scr(['n', 'x', .08])); this.nl = K.label('n ↔', 'pt org'); }, update(K) { this.nk.position.copy(K.V(2.4, -1.9, 2.4)); this.nl.position.copy(K.V(2.4, -1.9, 2.8)); } });

ext('polar', { init(K) { this.nk = K.knob(COL.org, scr(['nf', 'x', .1], ['nr', 'y', .04])); this.nl = K.label('n_φ ↔  n_r ↕', 'pt org'); }, update(K) { this.nk.position.copy(K.V(2.3, -2.3, 3)); this.nl.position.copy(K.V(2.3, -2.3, 3.4)); } });

ext('mass', { init(K) { this.ka = K.knob(COL.org, scr(['a', 'y', .008]), .11); this.kb = K.knob(COL.pur, scr(['b', 'y', .008]), .11); this.la = K.label('a ↕', 'pt org'); this.lb2 = K.label('b ↕', 'pt pur'); },
  update(K, p) { const ha = .35 * (1 + p.a * 1.95), hb = .35 * (1 + p.b * 1.95); this.ka.position.copy(K.V(1.95, .05, ha + .2)); this.kb.position.copy(K.V(.05, 1.95, hb + .2));
    this.la.position.copy(K.V(1.95, .05, ha + .55)); this.lb2.position.copy(K.V(.05, 1.95, hb + .55)); } });

ext('triple', { init(K) { this.pt.scale.setScalar(1.4); K.handle(this.pt, scr(['ph', 'x', .6], ['th', 'y', -.5])); this.nk = K.knob(COL.org, scr(['n', 'x', .05])); this.nl = K.label('n ↔', 'pt org'); },
  update(K, p) { this.nk.visible = this.nl.visible = p.m === 0; this.nk.position.copy(K.V(2, -2, 2)); this.nl.position.copy(K.V(2, -2, 2.4)); } });

ext('line', { init(K) { this.dot.scale.setScalar(1.4);
  K.handle(this.dot, { plane: () => K.planeY(this.dot.position.y), map: (q, p) => { const x = q.x, y = -q.z;
    if (p.m === 1) return { s: ang(Math.atan2(y, x)) / 360 };
    let best = 0, bd = 1e9; for (let i = 0; i <= 400; i++) { const [a, b] = L71(i / 400), d = (a - x) ** 2 + (b - y) ** 2; if (d < bd) { bd = d; best = i / 400; } } return { s: best }; } }); } });

ext('surfint', { init(K) { this.rk = K.knob(COL.org, scr(['R', 'y', .006])); this.rl = K.label('R ↕', 'pt org'); }, update(K, p) { this.rk.position.copy(K.V(0, 0, p.R + .5)); this.rl.position.copy(K.V(.3, 0, p.R + .6)); } });

ext('fields', { init(K) { this.lk = K.knob(COL.blue, { plane: () => K.planeY(-2), map: q => ({ b: ang(Math.atan2(-q.z - .9, q.x - 1.2)) }) }, .11); this.sk = K.knob(COL.org, scr(['s', 'y', .006])); this.sl = K.label('s ↕', 'pt org'); },
  update(K, p) { const b = p.b * deg; this.lk.visible = p.m === 0; this.sk.visible = this.sl.visible = p.m === 1; this.lk.position.copy(K.V(1.2 + Math.cos(b), .9 + Math.sin(b), -2));
    this.sk.position.copy(K.V(0, 0, 2.5)); this.sl.position.copy(K.V(.3, 0, 2.8)); } });

ext('curl', { init(K) { this.rk = K.knob(COL.org, hy(K, { position: { y: .03 } }, q => ({ R: Math.hypot(q.x, q.z) })), .12); this.wk = K.knob(COL.pur, scr(['w', 'x', .01]), .12); this.wl = K.label('ω ↔', 'pt pur'); this.rl = K.label('R', 'pt org'); },
  update(K, p) { this.rk.position.copy(K.V(p.R, 0, .03)); this.rl.position.copy(K.V(p.R + .25, 0, .2)); this.wk.position.copy(K.V(0, 0, .7)); this.wl.position.copy(K.V(.3, 0, 1)); } });
