/* engine.js - the single clock of the HTML render core.
 *
 * Every pixel is a pure function of t. Nothing here animates itself: there is no CSS
 * transition, no CSS animation, no requestAnimationFrame and no timer. MG.seek(t) computes the
 * whole frame from the spec and writes it to the DOM, so frame 3.40 s is the same frame however
 * the renderer got there, and two renders of the same spec produce the same pixels.
 *
 * The renderer (build/mg/render.py) asks for a frame, photographs it, and asks for the next.
 * The layering, the camera, the easing names and the shape vocabulary are the ported skills:
 * skills/layered-motion-design, skills/shapes-icons-visual-language,
 * skills/modern-illustration-characters, skills/arabic-motion-graphics-merge.
 */
(function () {
  "use strict";
  const SPEC = window.MG_SPEC;
  const W = SPEC.width, H = SPEC.height;

  const EASE = {
    linear: t => t,
    in: t => t * t * t,
    out: t => 1 - Math.pow(1 - t, 3),
    inout: t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
    back: t => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
    pop: t => { const c1 = 2.2, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); }
  };

  /* ---- shape vocabulary (skills/shapes-icons-visual-language) -------------------------- */
  function shapes(kind, w, h) {
    const s = Math.min(w, h), cx = w / 2, cy = h / 2;
    const R = (x, y, ww, hh, r, extra) =>
      `<rect x="${x}" y="${y}" width="${ww}" height="${hh}" rx="${r}" ${extra || ""}/>`;
    switch (kind) {
      case "card": return R(2, 2, w - 4, h - 4, Math.min(28, s * 0.12), 'fill="currentColor"');
      case "can": {
        const bw = w * 0.74, bx = (w - bw) / 2, top = h * 0.08, bot = h * 0.95;
        const body = `M${bx},${top} h${bw} v${bot - top} a${bw / 2},${h * 0.05} 0 0 1 ${-bw},0 Z`;
        return `<path d="${body}" fill="currentColor"/>` +
               `<path d="${body}" fill="#ffffff" opacity="0.10"/>` +
               `<rect x="${bx + bw * 0.08}" y="${top}" width="${bw * 0.10}" height="${bot - top}" fill="#ffffff" opacity="0.20"/>` +
               `<ellipse cx="${cx}" cy="${top}" rx="${bw / 2}" ry="${h * 0.04}" fill="#ffffff" opacity="0.45"/>` +
               `<ellipse cx="${cx}" cy="${top}" rx="${bw / 2 - 6}" ry="${h * 0.03}" fill="#000000" opacity="0.10"/>` +
               `<rect x="${bx + bw * 0.10}" y="${top + (bot - top) * 0.30}" width="${bw * 0.80}" height="${(bot - top) * 0.34}" rx="${bw * 0.06}" fill="#ffffff" opacity="0.94"/>`;
      }
      case "hex": {
        const p = [];
        for (let i = 0; i < 6; i++) {
          const a = (Math.PI / 180) * (60 * i - 30);
          p.push(`${(cx + cx * 0.98 * Math.cos(a)).toFixed(2)},${(cy + cy * 0.98 * Math.sin(a)).toFixed(2)}`);
        }
        return `<polygon points="${p.join(" ")}" fill="currentColor"/>`;
      }
      case "cylinder":
        return `<ellipse cx="${cx}" cy="${h * 0.14}" rx="${w * 0.44}" ry="${h * 0.11}" fill="currentColor"/>` +
               `<path d="M${w * 0.06},${h * 0.14} V${h * 0.86} a${w * 0.44},${h * 0.11} 0 0 0 ${w * 0.88},0 V${h * 0.14} Z" fill="currentColor"/>` +
               `<ellipse cx="${cx}" cy="${h * 0.14}" rx="${w * 0.44}" ry="${h * 0.11}" fill="#ffffff" opacity="0.18"/>`;
      case "gear": {
        const teeth = 8, r1 = s * 0.48, r2 = s * 0.34, pts = [];
        for (let i = 0; i < teeth * 2; i++) {
          const a = (Math.PI / teeth) * i, r = i % 2 ? r2 : r1;
          pts.push(`${(cx + r * Math.cos(a)).toFixed(2)},${(cy + r * Math.sin(a)).toFixed(2)}`);
        }
        return `<polygon points="${pts.join(" ")}" fill="currentColor"/><circle cx="${cx}" cy="${cy}" r="${s * 0.16}" fill="#FFF8EC"/>`;
      }
      case "shield":
        return `<path d="M${cx},${h * 0.04} L${w * 0.9},${h * 0.2} V${h * 0.48} C${w * 0.9},${h * 0.76} ${w * 0.68},${h * 0.9} ${cx},${h * 0.97} C${w * 0.32},${h * 0.9} ${w * 0.1},${h * 0.76} ${w * 0.1},${h * 0.48} V${h * 0.2} Z" fill="currentColor"/>`;
      case "cloud":
        return `<path d="M${w * 0.28},${h * 0.8} a${h * 0.18},${h * 0.18} 0 0 1 ${-h * 0.02},${-h * 0.35} a${h * 0.24},${h * 0.24} 0 0 1 ${h * 0.46},${-h * 0.06} a${h * 0.16},${h * 0.16} 0 0 1 ${h * 0.04},${h * 0.41} Z" fill="currentColor"/>`;
      case "envelope":
        return R(2, h * 0.18, w - 4, h * 0.64, 14, 'fill="currentColor"') +
               `<path d="M4,${h * 0.22} L${cx},${h * 0.56} L${w - 4},${h * 0.22}" fill="none" stroke="#FFF8EC" stroke-width="${Math.max(4, s * 0.05)}"/>`;
      case "doc":
        return `<path d="M${w * 0.16},4 H${w * 0.62} L${w * 0.84},${h * 0.22} V${h - 4} H${w * 0.16} Z" fill="currentColor"/>` +
               `<path d="M${w * 0.62},4 V${h * 0.22} H${w * 0.84}" fill="none" stroke="#FFF8EC" stroke-width="5"/>`;
      case "avatar":
        return `<circle cx="${cx}" cy="${h * 0.34}" r="${s * 0.22}" fill="currentColor"/>` +
               `<path d="M${w * 0.16},${h} a${w * 0.34},${h * 0.34} 0 0 1 ${w * 0.68},0 Z" fill="currentColor"/>`;
      case "diamond":
        return `<polygon points="${cx},4 ${w - 4},${h / 2} ${cx},${h - 4} 4,${h / 2}" fill="currentColor"/>`;
      case "pill":
        return R(2, 2, w - 4, h - 4, (h - 4) / 2, 'fill="currentColor"');
      case "coin":
        return `<circle cx="${cx}" cy="${cy}" r="${s * 0.47}" fill="currentColor"/>` +
               `<circle cx="${cx}" cy="${cy}" r="${s * 0.34}" fill="none" stroke="#FFF8EC" stroke-width="${Math.max(3, s * 0.05)}" stroke-dasharray="10 9"/>`;
      case "pin":
        return `<path d="M${cx},${h - 4} C${cx},${h - 4} ${w * 0.14},${h * 0.52} ${w * 0.14},${h * 0.34} a${w * 0.36},${h * 0.34} 0 0 1 ${w * 0.72},0 C${w * 0.86},${h * 0.52} ${cx},${h - 4} ${cx},${h - 4} Z" fill="currentColor"/>` +
               `<circle cx="${cx}" cy="${h * 0.34}" r="${s * 0.14}" fill="#FFF8EC"/>`;
      case "tag":
        return `<path d="M4,${h * 0.18} L${w * 0.52},4 L${w - 4},${h * 0.44} L${w * 0.56},${h - 4} L4,${h * 0.82} Z" fill="currentColor"/>` +
               `<circle cx="${w * 0.2}" cy="${h * 0.32}" r="${s * 0.07}" fill="#FFF8EC"/>`;
      case "stamp":
        return `<circle cx="${cx}" cy="${cy}" r="${s * 0.46}" fill="none" stroke="currentColor" stroke-width="${Math.max(6, s * 0.09)}"/>` +
               `<path d="M${w * 0.28},${cy} L${w * 0.45},${h * 0.68} L${w * 0.74},${h * 0.34}" fill="none" stroke="currentColor" stroke-width="${Math.max(7, s * 0.1)}" stroke-linecap="round" stroke-linejoin="round"/>`;
      case "phone":
        return R(4, 2, w - 8, h - 4, Math.min(34, s * 0.16), 'fill="currentColor"') +
               R(w * 0.34, h * 0.03, w * 0.32, h * 0.035, 6, 'fill="#FFF8EC" opacity="0.75"') +
               R(w * 0.1, h * 0.1, w * 0.8, h * 0.8, 10, 'fill="#FFF8EC" opacity="0.9"');
      case "heart":
        return `<path d="M${cx},${h * 0.92} C${w * 0.06},${h * 0.6} ${w * 0.06},${h * 0.14} ${cx},${h * 0.3} C${w * 0.94},${h * 0.14} ${w * 0.94},${h * 0.6} ${cx},${h * 0.92} Z" fill="currentColor"/>`;
      case "spark":
        return `<path d="M${cx},2 L${cx + w * 0.1},${cy - h * 0.1} L${w - 2},${cy} L${cx + w * 0.1},${cy + h * 0.1} L${cx},${h - 2} L${cx - w * 0.1},${cy + h * 0.1} L2,${cy} L${cx - w * 0.1},${cy - h * 0.1} Z" fill="currentColor"/>`;
      case "bars": {
        const n = 3, bw = w / (n * 1.8), gap = (w - n * bw) / (n + 1);
        let out = "";
        for (let i = 0; i < n; i++) {
          const bh = h * (0.45 + 0.25 * i);
          out += `<rect x="${gap + i * (bw + gap)}" y="${h - bh}" width="${bw}" height="${bh}" rx="${bw * 0.25}" fill="currentColor"/>`;
        }
        return out;
      }
      case "arrow":
        return `<path d="M4,${h * 0.5} H${w * 0.72}" fill="none" stroke="currentColor" stroke-width="${Math.max(6, h * 0.1)}" stroke-linecap="round"/>` +
               `<path d="M${w * 0.62},${h * 0.24} L${w - 4},${h * 0.5} L${w * 0.62},${h * 0.76}" fill="none" stroke="currentColor" stroke-width="${Math.max(6, h * 0.1)}" stroke-linecap="round" stroke-linejoin="round"/>`;
      case "line":
        return `<path d="M4,${cy} H${w - 4}" fill="none" stroke="currentColor" stroke-width="8" stroke-linecap="round"/>`;
      case "ring":
        return `<circle cx="${cx}" cy="${cy}" r="${s * 0.44}" fill="none" stroke="currentColor" stroke-width="${Math.max(4, s * 0.06)}"/>`;
      case "grid": {
        let out = "";
        for (let i = 1; i < 6; i++) out += `<line x1="${(w / 6) * i}" y1="0" x2="${(w / 6) * i}" y2="${h}" stroke="currentColor" stroke-width="2"/>`;
        for (let j = 1; j < 6; j++) out += `<line x1="0" y1="${(h / 6) * j}" x2="${w}" y2="${(h / 6) * j}" stroke="currentColor" stroke-width="2"/>`;
        return out;
      }
      default: return R(2, 2, w - 4, h - 4, 12, 'fill="currentColor"');
    }
  }

  /* ---- DOM build ---------------------------------------------------------------------- */
  const root = document.getElementById("root");
  const scenes = [];
  SPEC.scenes.forEach((sc, si) => {
    const sd = document.createElement("div");
    sd.className = "scene";
    sd.dataset.scene = sc.id;
    const cam = document.createElement("div");
    cam.className = "cam";
    sd.appendChild(cam);
    const layers = {};
    (sc.layers || []).forEach(L => {
      const ld = document.createElement("div");
      ld.className = "layer";
      ld.dataset.layer = L.id;
      ld.dataset.role = L.role || "";
      cam.appendChild(ld);
      layers[L.id] = { el: ld, spec: L };
    });
    const els = [];
    (sc.elements || []).forEach(e => {
      const d = document.createElement("div");
      d.className = "el";
      d.dataset.id = e.id;
      if (e.prop || e.plate || e.subject) d.dataset.prop = e.id;
      d.style.left = e.rect[0] + "px";
      d.style.top = e.rect[1] + "px";
      d.style.width = e.rect[2] + "px";
      d.style.height = e.rect[3] + "px";
      d.style.color = SPEC.palette[e.fill] || e.fill || "#14213D";
      let inner;
      if (e.shape === "textglyph") {
        inner = `<div class="glyph" style="font-size:${Math.min(e.rect[2], e.rect[3]) * 0.92}px;color:${SPEC.palette[e.fill] || e.fill}">${e.text || "؟"}</div>`;
      } else if (e.shape.startsWith("bg:")) {
        inner = `<div class="bgwrap ${e.shape.slice(3)}"></div>`;
      } else if (e.shape === "glow") {
        inner = `<div class="glow" style="background:radial-gradient(circle at 50% 50%, ${SPEC.palette[e.fill] || e.fill} 0%, rgba(255,248,236,0) 70%)"></div>`;
      } else {
        inner = `<svg viewBox="0 0 ${e.rect[2]} ${e.rect[3]}" width="100%" height="100%" preserveAspectRatio="none">${shapes(e.shape, e.rect[2], e.rect[3])}</svg>`;
      }
      d.innerHTML = inner;
      (layers[e.layer] || layers[(sc.layers[0] || {}).id]).el.appendChild(d);
      els.push({ el: d, spec: e, glyph: e.shape === "textglyph" ? d.querySelector(".glyph") : null });
    });
    const texts = [];
    (sc.texts || []).forEach(tx => {
      const d = document.createElement("div");
      d.className = "txt";
      d.dataset.id = tx.id;
      d.style.left = tx.zone[0] + "px";
      d.style.top = tx.zone[1] + "px";
      d.style.width = tx.zone[2] + "px";
      d.style.fontSize = (tx.size || 64) + "px";
      d.style.fontWeight = tx.weight || 900;
      d.style.color = SPEC.palette[tx.color] || tx.color || SPEC.palette.ink;
      d.style.textAlign = tx.align || "center";
      d.style.lineHeight = (tx.line || 1.16);
      const words = String(tx.text).split(" ");
      d.innerHTML = words.map((w, i) => `<span class="w"><span class="wi" data-i="${i}">${w}</span></span>`).join(" ");
      (layers[tx.layer] || layers[(sc.layers[0] || {}).id]).el.appendChild(d);
      texts.push({ el: d, spec: tx, words: [...d.querySelectorAll(".wi")] });
    });
    cam.style.transformOrigin = "0 0";
    root.appendChild(sd);
    scenes.push({ spec: sc, el: sd, cam, layers, els, texts });
  });

  /* ---- interpolation ------------------------------------------------------------------ */
  function keysAt(keys, t) {
    if (!keys || !keys.length) return null;
    if (t <= keys[0].t) return { a: keys[0], b: keys[0], u: 0 };
    const last = keys[keys.length - 1];
    if (t >= last.t) return { a: last, b: last, u: 0 };
    for (let i = 0; i < keys.length - 1; i++) {
      const a = keys[i], b = keys[i + 1];
      if (t >= a.t && t <= b.t) {
        const span = b.t - a.t;
        const u = span <= 0 ? 1 : (t - a.t) / span;
        return { a, b, u: (EASE[b.ease || "inout"] || EASE.inout)(u) };
      }
    }
    return { a: last, b: last, u: 0 };
  }
  const num = (a, b, u, k, dflt) => {
    const av = a[k] === undefined ? dflt : a[k];
    const bv = b[k] === undefined ? av : b[k];
    return av + (bv - av) * u;
  };

  function applyScene(sc, t) {
    const st = sc.spec.start_s, en = sc.spec.end_s;
    const local = Math.max(0, Math.min(en - st, t - st));
    const cam = sc.spec.camera || { from: { scale: 1, cx: W / 2, cy: H / 2 }, to: { scale: 1, cx: W / 2, cy: H / 2 } };
    const kk = keysAt(cam.keys, local);
    let scale, ccx, ccy;
    if (kk) {
      scale = num(kk.a, kk.b, kk.u, "scale", 1);
      ccx = num(kk.a, kk.b, kk.u, "cx", W / 2);
      ccy = num(kk.a, kk.b, kk.u, "cy", H / 2);
    } else {
      const u = (en - st) <= 0 ? 0 : local / (en - st);
      const e = (EASE[(cam.ease || "inout")]) ? EASE[cam.ease || "inout"](u) : u;
      scale = (cam.from.scale === undefined ? 1 : cam.from.scale) + ((cam.to.scale === undefined ? 1 : cam.to.scale) - (cam.from.scale === undefined ? 1 : cam.from.scale)) * e;
      ccx = cam.from.cx + (cam.to.cx - cam.from.cx) * e;
      ccy = cam.from.cy + (cam.to.cy - cam.from.cy) * e;
    }
    sc.cam.style.transformOrigin = `${ccx}px ${ccy}px`;
    sc.cam.style.transform = `scale(${scale})`;
    // parallax: every layer drifts against the camera by its own speed, so the background
    // travels less than the stage and the stage less than the subject (skills/layered-motion-design).
    const du = (en - st) <= 0 ? 0 : local / (en - st);
    Object.values(sc.layers).forEach(L => {
      const sp = (L.spec.speed === undefined ? 1 : L.spec.speed);
      const dir = L.spec.drift || "up";
      const amp = (L.spec.amp === undefined ? 26 : L.spec.amp);
      const dy = dir === "up" ? -amp * sp * du : amp * sp * du;
      const dx = dir === "left" ? -amp * sp * du : (dir === "right" ? amp * sp * du : 0);
      L.el.style.transform = `translate(${dx.toFixed(3)}px, ${dy.toFixed(3)}px)`;
    });
    sc.els.forEach(E => {
      const keys = E.spec.keys;
      const kk2 = keysAt(keys, local);
      if (!kk2) return;
      const a = kk2.a, b = kk2.b, u = kk2.u;
      const dx = num(a, b, u, "dx", 0), dy = num(a, b, u, "dy", 0);
      const sc2 = num(a, b, u, "scale", 1), rot = num(a, b, u, "rot", E.spec.rot || 0);
      const op = num(a, b, u, "alpha", 1);
      const draw = num(a, b, u, "draw", 1);
      E.el.style.transform = `translate(${dx.toFixed(3)}px, ${dy.toFixed(3)}px) rotate(${rot.toFixed(3)}deg) scale(${sc2.toFixed(4)})`;
      E.el.style.opacity = op.toFixed(3);
      const paths = E.el.querySelectorAll("path[stroke],line,circle[stroke]");
      if (paths.length) {
        paths.forEach(p => {
          if (!p.dataset.len) {
            try { p.dataset.len = String(p.getTotalLength()); } catch (err) { p.dataset.len = "0"; }
          }
          const len = parseFloat(p.dataset.len) || 0;
          if (len > 0 && E.spec.drawable) {
            p.style.strokeDasharray = len;
            p.style.strokeDashoffset = (len * (1 - draw)).toFixed(2);
          }
        });
      }
      if (E.glyph) E.glyph.style.color = SPEC.palette[E.spec.fill] || E.spec.fill;
      if (E.spec.fillKey) {
        const mix = num(a, b, u, "fill", 0);
        const c0 = SPEC.palette[E.spec.fillKey[0]], c1 = SPEC.palette[E.spec.fillKey[1]];
        E.el.style.color = mix < 0.5 ? c0 : c1;
      }
    });
    sc.texts.forEach(T => {
      const tx = T.spec;
      // the spec names these from_s / to_s; reading tx.from here left every text in a scene on
      // screen from the scene's first frame, and the closing line and the loop line painted on top
      // of each other. One field name, one picture.
      const from = (tx.from_s === undefined ? 0 : tx.from_s) - st;
      const to = (tx.to_s === undefined ? (en - st) : tx.to_s) - st;
      const stagger = tx.stagger === undefined ? 0.1 : tx.stagger;
      const outAt = tx.to_s === undefined ? null : tx.to_s - st;
      T.el.style.opacity = (local >= from && (outAt === null || local <= outAt)) ? "1" : "0";
      if (!(local >= from && (outAt === null || local <= outAt))) return;
      /* Arabic reveals as words that slide in from the right, never as a mask that sweeps the line.
       * A mask cutting a connected Arabic word shows a half letter, which reads as broken text, not
       * as animation; and a mask sweeping left-to-right shows the first fragment at the LEFT of the
       * line, which is the wrong end for Arabic (owner, 30 Dec 2026). So each word travels a short
       * distance in from the right of its own box and fades up: the reading order is the reveal
       * order, and no glyph is ever shown cut. `reveal: "mask"` keeps the old behaviour for Latin. */
      const rtl = (tx.dir || "rtl") !== "ltr";
      T.words.forEach((wd, i) => {
        const start = from + i * stagger - (tx.pre || 0);
        const dur = tx.word_dur === undefined ? 0.34 : tx.word_dur;
        const p = Math.max(0, Math.min(1, (local - start) / dur));
        const e = EASE[tx.reveal_ease || "out"](p);
        if (tx.reveal === "mask") {
          wd.style.clipPath = `inset(0 0 0 ${((1 - e) * 100).toFixed(2)}%)`;
          wd.style.transform = "";
        } else {
          wd.style.clipPath = "none";
          const travel = (tx.slide === undefined ? 0.34 : tx.slide);
          const dx = (1 - e) * travel * (rtl ? 1 : -1) * (tx.size || 64);
          wd.style.transform = `translateX(${dx.toFixed(2)}px)`;
        }
        wd.style.opacity = p <= 0 ? "0" : String(Math.min(1, e * 1.15).toFixed(3));
      });
      if (tx.pop_in !== undefined) {
        const p = Math.max(0, Math.min(1, (local - from) / (tx.pop_dur === undefined ? 0.3 : tx.pop_dur)));
        T.el.style.transform = `scale(${(0.86 + 0.14 * EASE.pop(p)).toFixed(4)})`;
      }
    });
  }

  let active = -1;
  function sceneIndexAt(t) {
    for (let i = 0; i < scenes.length; i++) {
      if (t >= scenes[i].spec.start_s && t < scenes[i].spec.end_s) return i;
    }
    return t < scenes[0].spec.start_s ? 0 : scenes.length - 1;
  }

  const MG = {
    seek(t) {
      const i = sceneIndexAt(t);
      if (i !== active) {
        scenes.forEach((s, j) => { s.el.style.display = j === i ? "block" : "none"; });
        active = i;
      }
      applyScene(scenes[i], t);
      window.MG_T = t;
      window.MG_SCENE = scenes[i].spec.id;
    },
    scenes() { return SPEC.scenes.map(s => ({ id: s.id, start_s: s.start_s, end_s: s.end_s, layers: (s.layers || []).map(l => ({ id: l.id, role: l.role, rect: l.rect })), events: s.events || [] })); },
    /* the label log the gate reads: text boxes and prop boxes as the frame actually lays them */
    labels() {
      const items = [];
      let z = 0;
      const sc = scenes[active];
      /* props first, then plates, then type: the log's z order is the paint order, and a label that
       * sits ON a card is a label on a plate (allowed), not a label covered by a prop (a defect). */
      sc.els.forEach(E => {
        if (!(E.spec.prop || E.spec.plate)) return;
        if (E.el.style.opacity === "0") return;
        const r = E.el.getBoundingClientRect();
        items.push({ z: z++, kind: E.spec.plate ? "plate" : "prop", text: "", tag: E.spec.id,
                     box: [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)] });
      });
      sc.texts.forEach(T => {
        if (T.el.style.opacity === "0") return;
        T.words.forEach(wd => {
          const r = wd.getBoundingClientRect();
          if (r.width < 1 || r.height < 1) return;
          items.push({ z: z++, kind: "text", text: wd.textContent, tag: T.spec.id,
                       box: [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)] });
        });
      });
      return items;
    }
  };
  window.MG = MG;

  /* The first frame is drawn before the page announces itself, so the renderer's first
   * screenshot is never a blank stage waiting for a layout pass. */
  document.fonts.ready.then(() => {
    MG.seek(0);
    window.MG_READY = true;
  });
})();
