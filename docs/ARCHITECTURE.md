# Architecture

## Build pipeline

```
src/legacy/template.html   (old app: CSS, lesson player, AI sheet, I18N, one classic <script> block)
   + src/shell.html        (new 3-column explorer markup + CSS, replaces the old <header>/<main>)
   + DATA_ALL              (25 quiz lessons × uz/ru/en, built by src/legacy/build.py from content*.py + tr*.py)
   + one <script type="module">: kit.js + scenes.js + interact.js + glossary.js + app.js + voice.js
                           (import/export lines stripped, TOPICS/CHS/DEFAULT_OPEN injected as JSON)
   → dist/index.html       (python3 src/build3d.py)
   → android/.../www/index.html  (python3 src/build_apk.py: local fonts/KaTeX, esbuild IIFE bundle of three.js + module)
```

`build3d.py` also patches the legacy script with string replacements, and asserts each replacement matched exactly once. If a legacy edit breaks one, the build stops with the snippet that failed. The patches are:
- the AI opener becomes `openAI(prefill)`, using the topic as context outside lessons;
- `onPhoto` is split into `onPhotoFile(file)` for paste and drop;
- `home()` calls the explorer;
- a bridge `window.MQB = {LANG, T, DATA, S, save, start, lid, math, esc, openAI, onPhotoFile, toast, connected, onHome, topicCtx}` is exposed.

## Runtime

- **Stage (`kit.js` → `createStage(host)`):**
  - one WebGLRenderer + CSS2DRenderer for labels, OrbitControls, and auto-fit of the camera to the scene's bounding box;
  - `load(scene, params)`, `set(k, v)`, `play()`, `resetView()`, `layers()`, `focus(i)`, `hide(i)`, `resetLayers()`, `handlePts()` (for tests).
- **Scene contract (`scenes.js`):**
  ```js
  SC.key = {
    params: [{k, l, min, max, step, v, opts?, show?(P)}],
    play: {k, from?, to?, dur, ease?: 'exp'} | null,   // null → Play rotates the camera
    cam: [x,y,z], tgt: [x,y,z], zoom?,                 // camera direction; distance is auto-fitted
    init(K, P), update(K, P), read(P) → [[label, value, fraction|null], ...],
    tick?(K, P, dt, t), post?(K, P)                    // per-frame animation; after first update
  }
  ```
  - Coordinates: `K.P(x, y, d)` is a vertical plane at depth `d`; `K.V(x, y, z)` is maths 3D with z up.
  - **Handles:** `K.handle(obj, {plane(P) → THREE.Plane, map(point, P) → {k: v}})` or `{screen: [{k, axis, per}]}`. Values are clamped to the slider range and step.
  - **Layers:** `K.layer(name, color)` or `K.byDepth([{name, color, d}])` groups curves. A tap focuses a layer, a drag moves it aside, 👁 hides it.
- **Explorer (`app.js`):** topic list, head, params (range + typed input with `parseNum`: `0,8`, `1/3`, `pi/2`, `sqrt(2)`), readouts with glossary "?", curve-layer chips, missions sheet (why / theory / 5 examples / practice), teacher locks, keyboard shortcuts (← → topic, Space play, F present), presentation mode.
- **Legacy engine (inside the template):**
  - lesson player: parts 1, 2 and practical;
  - AI sheet: Claude via `claude.use('sample')`, provider deep links, photo solve with "answers only / with explanation";
  - progress (localStorage + `db` per user at `data/users/<id>/progress`);
  - tooltips, I18N.

## Data

- `TOPICS[i] = {id, ch, pg, les:[legacy lesson ids], sc, col, t, sub, why, hist, uses[4], th[4], ex[5]:{q, s[], a}}`, where every text field is `{uz, ru, en}`.
- `les` links a textbook section to the syllabus quiz lessons (`S1-A12` … `S2-A18`) used by Practice.

## External dependencies (pinned)

- three.js 0.187.0: jsdelivr import map on the web, `node_modules` for the APK and tests.
- KaTeX 0.16.9: cdnjs on the web, local copy in the APK.
- Fonts: Outfit (headings/UI) and Nunito (legacy screens, Cyrillic); Google Fonts on the web, @fontsource files in the APK.
