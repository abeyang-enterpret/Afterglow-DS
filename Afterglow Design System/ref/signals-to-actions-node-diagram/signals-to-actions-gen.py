"""Builds signals-to-actions.dc.html (1920x720, canvas page "Home 3").
Modelled on Abe's reference (input rows -> light center box -> output cards, curved connectors), for Enterpret:
left = Signals (feedback sources), center = Enterpret E on a stone-100 box, right = Actions. Afterglow dark tokens,
orange-500 (#f97316, color-1) replaces the reference's purple. Only active lines carry travelling dots; several
signals can be active at once. Everything is drawn into a stage div in componentDidMount (plain DOM + SVG + rAF)."""
import json, pathlib
H = pathlib.Path(__file__).parent
FONT = '/_blob/43b9b52e6baba498db40c9fdd90a594f'

# Enterpret E mark (enterpret.com logo, first four paths of the wordmark; viewBox 0 0 22.64 22.64)
E_MARK = ('<path d="M0 17.8658H22.6416V20.2704H0V17.8658Z" fill-opacity="0.4"/>'
          '<path d="M0 2.38354H22.6416V4.78814H0V2.38354Z" fill-opacity="0.4"/>'
          '<path d="M0 10.1247H14.8847V12.5293H0V10.1247Z" fill-opacity="0.4"/>'
          '<path d="M18.4363 3.57964L14.8786 7.15923L12.5219 4.78814H8.24147L6.93922 6.09838V8.80201L8.2538 10.1247H14.8847V12.5293H8.24147L6.93922 13.8395V16.5431L8.2538 17.8658H12.5096L14.8786 15.4823L18.4363 19.0619L14.8786 22.6415L12.5219 20.2704H8.24147L5.88484 22.6415L2.32705 19.0619L4.84278 16.5307V13.8519L2.32705 11.3208L4.84278 8.78961V6.11078L2.32705 3.57964L5.88484 0L8.2538 2.38354H12.5096L14.8786 0L18.4363 3.57964Z"/>')

# v2 (2026-11-30, Abe's Supercut): '/day' dropped, box count follows volume (1.2k = 5 ... 58 = 1), hollow brand logos
LOGOS = json.loads((H / 'signals-to-actions-logos.json').read_text())  # id -> [viewBox, [paths]] (simple-icons, svgl Slack, Gong from unify-illustrations)
SIGNALS = [
    {'label': 'Support tickets', 'value': '412', 'level': 4, 'logo': 'zendesk'},
    {'label': 'Sales calls', 'value': '86', 'level': 2, 'logo': 'gong'},
    {'label': 'App reviews', 'value': '1.2k', 'level': 5, 'logo': 'appstore'},
    {'label': 'NPS surveys', 'value': '58', 'level': 1, 'logo': 'qualtrics'},
    {'label': 'Slack threads', 'value': '238', 'level': 3, 'logo': 'slack'},
    {'label': 'Community posts', 'value': '37', 'level': 1, 'logo': 'discourse'},
]
ACTIONS = [
    {'label': 'Linear issue', 'value': 'ENG-2184', 'sub': '27 linked', 'meter': 'fill', 'n': 20, 'on': 6},
    {'label': 'Slack alert', 'value': '#cx-escalations', 'meter': 'pair', 'n': 16, 'on': 9},
    {'label': 'Roadmap vote', 'value': '+27', 'meter': 'dash', 'n': 16, 'on': 0},
    {'label': 'Weekly digest', 'value': 'Mon 9:00 AM', 'meter': None},
]
# each beat: active signals -> one action
BEATS = [
    {'s': [0, 4], 'a': 0}, {'s': [1], 'a': 1}, {'s': [2, 3, 5], 'a': 2},
    {'s': [0, 1], 'a': 3}, {'s': [4, 5], 'a': 1}, {'s': [2], 'a': 0},
]

PROPS = {
    'mode': {'editor': 'enum', 'default': 'Dark', 'options': ['Dark', 'Light'], 'section': 'Frame'},
    'background': {'editor': 'enum', 'default': 'Page', 'options': ['Page', 'Well'], 'section': 'Frame'},
    'play': {'editor': 'boolean', 'default': True, 'section': 'Motion'},
    'beat': {'editor': 'range', 'default': 3.2, 'min': 1.6, 'max': 8, 'step': 0.2, 'unit': 's', 'section': 'Motion'},
    'dotSpeed': {'editor': 'range', 'default': 220, 'min': 60, 'max': 600, 'step': 10, 'unit': 'px/s', 'section': 'Motion'},
    'dotsPerLine': {'editor': 'int', 'default': 2, 'min': 1, 'max': 4, 'step': 1, 'section': 'Motion'},
    '$preview': {'width': 1920, 'height': 720},
}
DEFAULTS = {k: v['default'] for k, v in PROPS.items() if k[0] != '$'}

JS = r"""
const LOGOS = __LOGOS__, SIGNALS = __SIGNALS__, ACTIONS = __ACTIONS__, BEATS = __BEATS__, E_MARK = __EMARK__, DEF = __DEFAULTS__;
const W = 1920, HT = 720, XF = 200; let OR = '#F97316';  // v4: XF = cross-fade, old line fades out then new fades in
const NS = 'http://www.w3.org/2000/svg';
const el = (tag, attrs, parent, svg) => {
  const n = svg ? document.createElementNS(NS, tag) : document.createElement(tag);
  for (const k in attrs || {}) { if (k === 'style') n.style.cssText = attrs[k]; else if (k === 'text') n.textContent = attrs[k]; else n.setAttribute(k, attrs[k]); }
  if (parent) parent.appendChild(n); return n;
};
// geometry
const L = { x: 40, w: 528, h: 80, gap: 12 }; L.top = (HT - (SIGNALS.length * L.h + (SIGNALS.length - 1) * L.gap)) / 2;
const R = { x: 1352, w: 528, h: 128, gap: 12 }; R.top = (HT - (ACTIONS.length * R.h + (ACTIONS.length - 1) * R.gap)) / 2;
const B = { s: 232 }; B.x = (W - B.s) / 2; B.y = (HT - B.s) / 2;
const PIN = 22; const pinY = (i, n) => B.y + B.s / 2 + (i - (n - 1) / 2) * PIN;  // v3: dots packed closer, centered on the box

class Component extends DCLogic {
  constructor(props) { super(props); this.stageRef = React.createRef(); this.raf = 0; this.key = ''; }
  opts() { const p = { ...DEF }; for (const k in this.props) if (this.props[k] !== undefined) p[k] = this.props[k]; return p; }
  pal(p) {
    // v5: Dark / Light. The Enterpret box is inverted against the mode (white box + near-black E in dark, the reverse in light).
    if (p.mode === 'Light') {
      const base = { or: '#EA580C', txtOn: '#0C0A09', txtOff: '#78716C', logo: '#78716C', box: '#0C0A09', ink: '#FFFFFF', edge: '#D6D3D1', meterOff: '#D6D3D1' };
      return p.background === 'Well'
        ? { ...base, bg: '#F5F5F4', row: '#FFFFFF', line: '#D6D3D1', node: '#A8A29E', off: '#D6D3D1' }
        : { ...base, bg: '#FFFFFF', row: '#F5F5F4', line: '#D6D3D1', node: '#A8A29E', off: '#D6D3D1' };
    }
    const base = { or: '#F97316', txtOn: '#FAFAF9', txtOff: '#A8A29E', logo: '#A8A29E', box: '#F5F5F4', ink: '#0C0A09' };
    return p.background === 'Well'
      ? { ...base, bg: '#1C1917', row: '#292524', line: '#44403C', node: '#57534E', off: '#57534E', edge: '#57534E', meterOff: '#57534E' }
      : { ...base, bg: '#0C0A09', row: '#1C1917', line: '#292524', node: '#44403C', off: '#44403C', edge: '#44403C', meterOff: '#44403C' };
  }
  componentDidMount() { this.build(); }
  componentDidUpdate() { this.build(); }
  componentWillUnmount() { cancelAnimationFrame(this.raf); this.raf = 0; }
  build() {
    const stage = this.stageRef.current; if (!stage) return;
    const p = this.opts(); const key = JSON.stringify(p);
    if (key === this.key && stage.firstChild) return;
    this.key = key; cancelAnimationFrame(this.raf); stage.innerHTML = '';
    const P = this.pal(p); this.P = P; this.p = p; OR = P.or;
    const svg = el('svg', { width: W, height: HT, viewBox: `0 0 ${W} ${HT}`, style: 'position:absolute;left:0;top:0;overflow:visible' }, stage, true);
    const defs = el('defs', {}, svg, true); let gid = 0;
    const fadeGrad = (xa, xb, color) => { const id = 'sa-g' + (gid++);
      const g = el('linearGradient', { id, gradientUnits: 'userSpaceOnUse', x1: xa, y1: 0, x2: xb, y2: 0 }, defs, true);
      [[0, 0], [0.2, 1], [0.8, 1], [1, 0]].forEach(([o, a]) => el('stop', { offset: o, 'stop-color': color, 'stop-opacity': a }, g, true));
      return `url(#${id})`; };
    const gBase = el('g', { fill: 'none', 'stroke-width': 1.5 }, svg, true);
    const gHot = el('g', { fill: 'none', 'stroke-width': 1.5 }, svg, true);
    const gNode = el('g', {}, svg, true);
    const gDot = el('g', {}, svg, true);
    // a connector: a circle at each end (never touching the boxes), a gap, then a line that fades in and out
    const RAD = 4, OFF = 14;
    const mkLine = (xa, ya, xb, yb, c1, c2) => {
      const sa = xa + OFF, sb = xb - OFF;  // v3: solid line that runs into the end dots
      const d = `M${sa} ${ya} C${c1} ${ya} ${c2} ${yb} ${sb} ${yb}`;
      const base = el('path', { d, stroke: P.line }, gBase, true);
      const hot = el('path', { d, stroke: OR, style: 'opacity:0' }, gHot, true);
      const len = base.getTotalLength();
      const nodes = [[xa + OFF, ya], [xb - OFF, yb]].map(([cx, cy]) =>
        el('circle', { cx, cy, r: RAD, fill: P.node }, gNode, true));
      return { base, hot, len, nodes, dots: [], on: false, k: 0, phase: Math.random() };
    };
    // signals (left)
    this.sig = SIGNALS.map((s, i) => {
      const y = L.top + i * (L.h + L.gap), cy = y + L.h / 2, py = pinY(i, SIGNALS.length);
      const row = el('div', { class: 'sa-row', style: `left:${L.x}px;top:${y}px;width:${L.w}px;height:${L.h}px;background:${P.row}` }, stage);
      const chip = el('div', { class: 'sa-chip', style: `border-color:${P.edge}` }, row);
      const [vb, paths] = LOGOS[s.logo];
      const pip = el('svg', { viewBox: vb, width: 22, height: 22, class: 'sa-logo', fill: P.logo, 'fill-opacity': 0.45, role: 'img', 'aria-label': s.logo }, chip, true);
      pip.innerHTML = paths.map(d => `<path d="${d}"/>`).join('');  // v3: solid marks, low opacity (only the chip is a stroke)
      const lab = el('div', { class: 'sa-lab', text: s.label }, row);
      const meter = el('div', { class: 'sa-meter' }, row);
      const bars = Array.from({ length: s.level }, () => el('i', { style: `background:${P.meterOff}` }, meter));
      const val = el('div', { class: 'sa-val', text: s.value }, row);
      const x0 = L.x + L.w, x1 = B.x;
      return { row, pip, lab, val, bars, level: s.level, line: mkLine(x0, cy, x1, py, x0 + 150, x1 - 130), dir: 1 };
    });
    // box
    const box = el('div', { class: 'sa-box', style: `background:${P.box};left:${B.x}px;top:${B.y}px;width:${B.s}px;height:${B.s}px` }, stage);
    const mark = el('svg', { viewBox: '0 0 22.64 22.64', width: 76, height: 76, fill: P.ink, 'aria-label': 'Enterpret', role: 'img' }, box, true);
    mark.innerHTML = E_MARK;
    // actions (right)
    this.act = ACTIONS.map((a, i) => {
      const y = R.top + i * (R.h + R.gap), cy = y + R.h / 2, py = pinY(i + 1, ACTIONS.length + 2);
      const card = el('div', { class: 'sa-card', style: `left:${R.x}px;top:${y}px;width:${R.w}px;height:${R.h}px;background:${P.row}` }, stage);
      const head = el('div', { class: 'sa-head' }, card);
      const lab = el('div', { class: 'sa-lab', text: a.label }, head);
      const val = el('div', { class: 'sa-val' }, head);
      el('span', { text: a.value }, val);
      if (a.sub) el('span', { class: 'sa-sub', text: ' / ' + a.sub }, val);
      const chip = el('div', { class: 'sa-chip sa-chip-r', style: `border-color:${P.edge}` }, card);
      const pip = el('i', { class: 'sa-pip', style: `background:${P.off}` }, chip);
      const cells = [];
      if (false && a.meter) {  // v3: action meters removed
        const m = el('div', { class: 'sa-cells' }, card);
        const rows = a.meter === 'pair' ? 2 : 1;
        for (let r = 0; r < rows; r++) { const line = el('div', {}, m);
          for (let k = 0; k < a.n; k++) cells.push({ r, k, n: el('i', {}, line) }); }
      }
      const x0 = B.x + B.s, x1 = R.x;
      return { a, card, lab, val, pip, cells, fill: a.on, line: mkLine(x0, py, x1, cy, x0 + 130, x1 - 150), dir: 1 };
    });
    this.dotLayer = gDot; this.beatI = -1; this.t0 = performance.now();
    this.paintCells();
    this.setBeat(0, true);
    if (p.play) { const tick = (t) => { this.frame(t); this.raf = requestAnimationFrame(tick); }; this.raf = requestAnimationFrame(tick); }
    else this.frame(this.t0 + 900);
  }
  paintCells() {
    for (const A of this.act || []) {
      const t = A.a.meter, hot = A.line.on;
      for (const c of A.cells) {
        const filled = t === 'pair' && c.r === 0 ? true : c.k < A.fill;
        const outline = !filled && t !== 'fill';
        c.n.style.background = filled ? (hot ? OR : '#57534E') : (outline ? 'transparent' : '#292524');
        c.n.style.borderColor = outline ? '#44403C' : 'transparent';
        c.n.className = t === 'dash' && !filled ? 'dash' : '';
      }
    }
  }
  // lines don't snap: Ln.k eases 0<->1 over XF ms in frame(); dots ride the line until it has faded out
  // every row/card colour change is a tween stepped in frame() (CSS transitions stall on a busy page)
  tw(node, key, to, delay) {
    const attr = key === 'fill' || key === 'fill-opacity';
    const put = (v) => attr ? node.setAttribute(key, v) : (node.style[key] = v);
    const T = node._tw || (node._tw = {});
    const cur = T[key] ? T[key].now : to;
    if (this._inst || !this.p.play || cur === to) { put(to); T[key] = { now: to }; if (this.twSet) this.twSet.delete(node); return; }
    T[key] = { now: cur, from: cur, to, t0: performance.now() + (delay || 0), put };
    (this.twSet || (this.twSet = new Set())).add(node);
  }
  twStep(t) {
    if (!this.twSet) return;
    const hex = (c) => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
    const mix = (a, b, e) => { if (typeof a === 'number') return +(a + (b - a) * e).toFixed(3);
      const A = hex(a), B = hex(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * e).toString(16).padStart(2, '0')).join(''); };
    for (const node of this.twSet) {
      let live = false;
      for (const key in node._tw) { const w = node._tw[key]; if (w.to === undefined) continue;
        const k = Math.min(1, Math.max(0, (t - w.t0) / XF)), e = k * k * (3 - 2 * k);
        w.now = k >= 1 ? w.to : mix(w.from, w.to, e); w.put(w.now);
        if (k >= 1) delete w.to; else live = true; }
      if (!live) this.twSet.delete(node);
    }
  }
  setLine(Ln, on) {
    Ln.on = on;
    for (const n of Ln.nodes) this.tw(n, 'fill', on ? OR : this.P.node);
    if (on && !Ln.dots.length) for (let k = 0; k < this.p.dotsPerLine; k++)
      Ln.dots.push(el('circle', { r: 4, fill: OR, style: 'opacity:0' }, this.dotLayer, true));
    if (!this.p.play) { Ln.k = on ? 1 : 0; Ln.hot.style.opacity = Ln.k; }
  }
  // two-step change: whatever goes dark fades out first, whatever lights up fades in XF ms later
  stage2(offFn, onFn, delay) {
    offFn(); if (!this.p.play) { onFn(); return; }
    this.timers.push(setTimeout(onFn, delay + XF));
  }
  setSig(S, on) {
    this.setLine(S.line, on);
    const C = this.P;
    this.tw(S.lab, 'color', on ? C.txtOn : C.txtOff); this.tw(S.val, 'color', on ? C.txtOn : C.txtOff);
    S.bars.forEach((bar, j) => this.tw(bar, 'background', on ? OR : C.meterOff, on ? j * 90 : 0));
    this.tw(S.pip, 'fill', on ? OR : C.logo); this.tw(S.pip, 'fill-opacity', on ? 0.9 : 0.45);
  }
  setAct(A, on) {
    this.setLine(A.line, on); this.tw(A.pip, 'background', on ? OR : this.P.off);
    this.tw(A.lab, 'color', on ? this.P.txtOn : this.P.txtOff); this.tw(A.val, 'color', on ? this.P.txtOn : this.P.txtOff);
  }
  setBeat(i, first) {
    const b = BEATS[i % BEATS.length]; this.beatI = i;
    (this.timers || []).forEach(clearTimeout); this.timers = [];
    if (first) { this._inst = true; this.sig.forEach((S, k) => this.setSig(S, b.s.includes(k))); this.act.forEach((A, k) => this.setAct(A, k === b.a)); this._inst = false; return; }
    const sOn = this.sig.filter((S, k) => b.s.includes(k) && !S.line.on), sOff = this.sig.filter((S, k) => !b.s.includes(k) && S.line.on);
    this.stage2(() => sOff.forEach(S => this.setSig(S, false)), () => sOn.forEach(S => this.setSig(S, true)), 0);
    this.timers.push(setTimeout(() => {
      const aOn = this.act.filter((A, k) => k === b.a && !A.line.on), aOff = this.act.filter((A, k) => k !== b.a && A.line.on);
      this.stage2(() => aOff.forEach(A => this.setAct(A, false)), () => aOn.forEach(A => this.setAct(A, true)), 0);
    }, this.p.play ? 520 : 0));
  }
  frame(t) {
    const p = this.p, el0 = Math.max(0, (t - this.t0) / 1000);
    const beat = Math.floor(el0 / p.beat);
    if (p.play && beat !== this.beatI) this.setBeat(beat);
    const dt = this.tPrev ? Math.max(0, t - this.tPrev) : 0; this.tPrev = t;
    this.twStep(t);
    const all = this.sig.map(s => s.line).concat(this.act.map(a => a.line));
    for (const Ln of all) {
      const goal = Ln.on ? 1 : 0;
      if (Ln.k !== goal) { Ln.k = goal ? Math.min(1, Ln.k + dt / XF) : Math.max(0, Ln.k - dt / XF); Ln.hot.style.opacity = Ln.k.toFixed(3); }
      if (!Ln.on && Ln.k === 0 && Ln.dots.length) { for (const d of Ln.dots) d.remove(); Ln.dots = []; }
      if (!Ln.dots.length) continue;
      const n = Ln.dots.length, period = Ln.len / p.dotSpeed;
      Ln.dots.forEach((d, k) => {
        const u = ((el0 / period) + Ln.phase + k / n) % 1;
        const q = Ln.base.getPointAtLength(u * Ln.len);
        d.setAttribute('cx', q.x); d.setAttribute('cy', q.y);
        const fade = Math.min(1, u / 0.2, (1 - u) / 0.2);
        d.style.opacity = (fade * Ln.k).toFixed(3);
      });
    }
  }
  renderVals() {
    const p = this.opts();
    if (this.stageRef.current) setTimeout(() => this.build(), 0);
    return { stageRef: this.stageRef, bg: this.pal(p).bg };
  }
}
"""

CSS = """
@font-face{font-family:'Enterpret Sans';src:url(%s) format('woff2');font-weight:400 700;font-display:swap}
body{margin:0}
.sa-stage{font-family:'Enterpret Sans','Public Sans','Helvetica Neue',Arial,sans-serif;color:#FAFAF9;font-variant-numeric:tabular-nums}
.sa-row,.sa-card{position:absolute;box-sizing:border-box;border-radius:8px}  /* radius-m: cards */
.sa-box{position:absolute;box-sizing:border-box;border-radius:12px}  /* radius-l: large panel */
.sa-row{display:flex;align-items:center;padding:0 24px 0 18px;gap:18px}
.sa-chip{width:44px;height:44px;border-radius:6px;display:flex;align-items:center;justify-content:center;flex:none;box-sizing:border-box;border:1.5px solid;background:transparent}
.sa-logo{display:block;overflow:visible}
.sa-pip{display:block;width:10px;height:10px;border-radius:2px}
.sa-lab{font-size:20px;line-height:28px;font-weight:400;color:#A8A29E;flex:1;white-space:nowrap}
.sa-val{font-size:20px;line-height:28px;font-weight:400;color:#A8A29E;white-space:nowrap;text-align:right;min-width:52px}
.sa-sub{opacity:.5}
.sa-meter{display:flex;gap:4px;justify-content:flex-end}
.sa-meter i{display:block;width:11px;height:11px;border-radius:2px}
.sa-card{padding:0 96px 0 24px;display:flex;flex-direction:column;justify-content:center}
.sa-head{display:flex;align-items:center;justify-content:space-between;gap:16px}
.sa-head .sa-lab{flex:1}
.sa-chip-r{position:absolute;right:24px;top:50%%;margin-top:-22px}
.sa-cells{margin-top:20px;display:flex;flex-direction:column;gap:4px}
.sa-cells>div{display:flex;gap:4px}
.sa-cells i{display:block;width:12px;height:12px;border-radius:2px;box-sizing:border-box;border:1px solid transparent;transition:background 200ms,border-color 420ms}
.sa-cells i.dash{border-style:dashed}
.sa-box{display:flex;align-items:center;justify-content:center}
""" % FONT

TPL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Signals to Actions</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>%s</style>
</helmet>
<div style="position: relative; width: 1920px; height: 720px; overflow: hidden; background: {{bg}}">
<div class="sa-stage" ref="{{stageRef}}" role="img" aria-label="Feedback signals flow into Enterpret and come out as actions" style="position: absolute; left: 0; top: 0; width: 1920px; height: 720px"></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='%s'>%s</script>
</body>
</html>
"""

js = (JS.replace('__SIGNALS__', json.dumps(SIGNALS)).replace('__ACTIONS__', json.dumps(ACTIONS))
        .replace('__BEATS__', json.dumps(BEATS)).replace('__EMARK__', json.dumps(E_MARK)).replace('__DEFAULTS__', json.dumps(DEFAULTS)).replace('__LOGOS__', json.dumps(LOGOS)))
html = TPL % (CSS, json.dumps(PROPS), js)
(H / 'signals-to-actions.dc.html').write_text(html)
print(len(html))
