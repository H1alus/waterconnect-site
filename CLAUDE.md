# Water Connect: presentation site

A single-page static site for **Water Connect**, a startup that makes IoT sensors and an AI dashboard to detect pollution, leaks and theft in water networks. The content comes from `WaterConnectPitchPresentation.pdf` and the client's Canva deck.

- **Repo:** https://github.com/H1alus/waterconnect-site (branch `main`)
- **Hosting:** GitHub Pages from `main`, folder `/ (root)`, at https://h1alus.github.io/waterconnect-site/. The `.nojekyll` file makes Pages serve the files as they are. Pages has to be enabled by the owner in Settings → Pages; don't try to enable it with the stored git token.
- **No build step:** plain HTML, CSS and JS. Run it locally with `python3 -m http.server 8765` (also set up in `.claude/launch.json` as "site").
- **The client works in Italian:** talk to them in Italian. The site's default language is English, with an Italian switch.
- **Change log:** every major change goes into [`log.md`](log.md), one entry per change rather than per prompt. Add it in the same commit.

## Repo structure

```
index.html                  the whole site: markup, page CSS (two <style> blocks in <head>) and page scripts (end of <body>)
img/                        the client's images (Canva originals at full resolution, plus -280/-360/-480/-640 srcset copies)
  device.svg                the sensor, hand-drawn vector (hero, roadmap, "rider"); device.png is the original render it was traced from
  logo.svg, logo-mark.svg   the logo; logo-mark is cropped to the drop (viewBox 76 74 786 1143)
  dashboard.jpg             the dashboard screenshot
  <name>.png                team portraits, background removed (RGBA)
assets/                     the taste-skill kit (copied in, don't edit: theme it from index.html)
  system.css, system.js     tokens, grid, sections, nav, footer
  layout/                   heroes, layout.css/js, check.mjs (the layout checker)
  ui/, motion/, backgrounds/, moments/, icons/ ...
  scrollcraft/scrollcraft.js   the scroll-craft engine (copied in, never edited)
scrollcraft/                the scroll-craft workspace: builds/water-connect/BRIEF.md, FINGERPRINTS.md
favicon.png, logo.jpeg      the client's original logo
WaterConnectPitchPresentation.pdf   the source deck
.taste-skill/, shots/       local only (Chrome profiles, screenshots), git-ignored
```

## The page (index.html)

The sections, in order (by `id`):

| Section | What it shows | Notes |
|---|---|---|
| `.intro` | Entrance animation (about 6 s, on every load, skipped under reduced motion, and a click or key skips it) | A drop falls into the water; the water rises to the top edge and dissolves while the submerged part turns into the logo's outline (pindaco.it style). The logo fills, slides aside for **WATER CONNECT** (Open Sauce One Bold, WATER `#24aacc`, CONNECT `#f4f7f9`) and flies into the bar. All of it lives in one inline SVG. An attempt to rebuild it as GPU layers was reverted (the drop no longer met the splash). |
| `header.nav` | Floating glass bar after pindaco.it: logo, Modules / Dashboard / Market / Team, Contact us, **IT/EN**, **sun/moon** | The frost is on `::before`, because a backdrop-filter on the bar would break the dropdown's blur. The bar hides with a small bounce once the footer reaches 55% of the screen. |
| hero | h1, lead text, the sensor cut-out on a glow | |
| `#problema` | "From source to tap is broken" plus a facts card (number left, phrase right) and three static photos | |
| `#moduli` | Poseidon / Echo / Hygea cards | On tablet the cards lie sideways (text left, photo right). |
| `#dashboard` (`.g2`, 2 screens) | The dashboard screenshot (it tilts up as you scroll), four benefits, a map close-up | |
| `#fonte` | "From source / to tap" in glass letters (a gradient from cyan to white, or to navy in the light theme) | The two `.fonte__line` spans sway in opposite directions with scroll speed, using transforms only. An SVG displacement filter was dropped because it was grainy and heavy. |
| `#percorso` | Roadmap S1–S4, pinned (`data-sc-act="pin"`, span 2.6) | The sensor ("rider") flies from `.fonte__dock` onto the roadmap on desktop. Stages light up as you scroll, and the rail runs from the S1 dot to the S4 dot (measured in JS). Under 640px it isn't pinned: stages light at 72% of the viewport height. The dots are solid cyan and glow when lit. |
| `#mercato` | Market text plus a chart built by JS from `data-chart` | Bars grow from 0, left to right, once the chart enters the screen. The box is cyan in the dark theme and white glass with cyan bars in the light theme. |
| `#team` | Four portraits | Four across from 768px, two by two on phones. |
| `footer.closing#contact` | "Here's how to reach us" plus Contact us, the big WATER CONNECT lockup (as wide as the page lines), links | |

### Design system

- **Brand colours:** `#0e0637` navy, `#24aacc` cyan, `#f4f7f9` off-white, `#aab7c4` grey. The theme is set by the `--p-*` tokens on `:root`, and `assets/system.css` builds `--bg`, `--ink` and the rest from them.
- **Light theme:** `html[data-theme="light"]` overrides the tokens: ground `#f4f7f9`, ink navy, accent text `#0f7f9e`, buttons still `#24aacc`. The light-theme rules sit together near the end of the second `<style>` block. Anything new with a hardcoded colour needs a light-theme rule.
- **Glass cards:** `.glass-card, .card, .app-shot, #team .tile__media, .menu-card` share fill `--gc-bg`, `backdrop-filter: blur(31px) saturate(160%)`, no borders and no white edges (the client asked for seamless cards). Keep the backdrop blur: removing it was reverted.
- **Light orbs:** each section has an `<svg class="orbs">` with circles filled from shared gradients (`#orb-c`, `#orb-g`, `#orb-b`). They use `overflow: visible` so the light flows across section edges without seams. Don't clip them.
- **Type:** IBM Plex Sans/Mono (Google Fonts); Open Sauce One 700 (jsDelivr `@fontsource/open-sauce-one@5.3.0`) for the WATER CONNECT name. The type scale is bumped up from the kit's defaults (tokens `--t-*` and `--ly-*`).
- **Centring:** section heads are centred; when columns stack below 1024px, their text centres too.

### Scripts (end of `<body>`)

1. **Entrance timeline:** draw, then the name at 3.4 s, then the flight at 5.2 s; it lands on `animationend` with a 1.7 s fallback.
2. **i18n:** the `IT` array lists `[selector, index | 'all', 'html' | 'text' | attribute, Italian]`. The English is read from the DOM on first run. The choice is stored in `localStorage['wc-lang']`, and an early inline script in `<head>` sets `<html lang="it">` before paint. **When you add or change visible text, add or update its Italian entry.**
3. **DOMContentLoaded:**
   - Lenis smooth scroll, paused during the intro and while the menu is open; anchor links scroll through Lenis.
   - **Snapping** (inside the Lenis block): when a gesture ends, the page settles with the nearest screen centred. One-screen sections have one stop (their centre), `--h: 2` sections have two; the pinned roadmap and any screen taller than the viewport scroll freely between a top and a bottom stop. A gesture over 30px always moves to the next stop in its direction. Wheel waits 140ms after the last wheel event; touch, keys and scrollbar wait 160ms after the scroll. Anchor links go to the section's first stop. No snapping under reduced motion (Lenis is off).
   - The theme switch (`localStorage['wc-theme']`, applied early in `<head>`).
   - The bar hiding at the footer.
   - The `#fonte` sway.
   - Building the chart.
   - `ScrollCraft.mount(document)`.
   - The roadmap rail and the rider.
   - The dashboard tilt.
   - Starting the chart animation.
4. **Kit modules:** `assets/system.js`, `motion/motion.js`, `layout/layout.js`.

**Defaults:** dark theme and English, unless the visitor has picked otherwise.

## Skills used

### taste-skill: `design-taste-frontend` 2.5.1
Installed at `~/.claude/plugins/cache/taste-skill/taste-skill/2.5.1/skills/taste-skill` (called `K` below). The site is built on its kit (`assets/`).

- **Chrome:** the checks need a browser. Use snap Chromium with `export CHROME_PATH=/snap/bin/chromium`, and give **every run its own new profile dir** (`--profile .taste-skill/chrome-<new>`), because stale snap Chrome processes can't be killed from the sandbox.
- **Layout check:** `node assets/layout/check.mjs --url http://localhost:8765/index.html --sizes 1440x900,1024x768,820x1180,390x844 --profile .taste-skill/chrome-XX`. Expected findings: `#percorso` is flagged screen-height/sparse at desktop and tablet (the pin is intentional), and at 360x640 `#moduli` runs about 2.07 screens.
- **Other scripts:** `node $K/scripts/copy-lint.mjs` (copy rules), `$K/scripts/consistency.mjs`, `$K/scripts/perf.mjs <url>` (load timing only, not scroll), and `$K/scripts/gate.mjs` (finish gate, prints `GATE: PASS/FAIL`).
- **Waivers:** in `.taste-skill/waivers.json` (git-ignored, at most 5): card-layout (team), cta (hero; the client removed the button), container-edges for `div.intro` and `header.nav`, and one-section `h2#fonte-h`.
- **House rules:** one section per screen, equal edges, no captions, plus a hero entrance and moments. Client requests have overridden some of them (centred heads, bigger type), and that is fine.

### nateherk-design: `scroll-craft` 0.3.1
Installed at `~/.claude/plugins/cache/nateherk/nateherk-design/0.3.1/skills/scroll-craft`.

- **Engine:** `assets/scrollcraft/scrollcraft.js`, copied in and **never edited**. Its CSS was not copied, because its global resets would change the theme; the minimal structural rules are in the page.
- **API used:**
  - `data-sc-act="flow|pin"` on every section, with `data-sc-span` on the pin.
  - `[data-sc-stage]` (sticky).
  - `data-sc-parallax="<rate>"`, which moves an element by rate × (p − 0.5) × 100 px.
  - `ScrollCraft.mount(document)`.
- **Workspace:** `scrollcraft/`. It holds `builds/water-connect/BRIEF.md` (written by Claude under creative delegation; the peak is the sensor riding into the roadmap) and the build's row in `FINGERPRINTS.md`.
- **Parallax:** the client asked for scroll motion on every section without changing the theme. Parallax is on row grids, not single cards, so cards stay aligned. The `#problema` photos are static at the client's request.

### Canva connector (MCP)
- The full-resolution photos were taken from the client's Canva deck by exporting it as PPTX and pulling `ppt/media`.
- Canva's background remover needs a paid plan, which isn't available. The client supplies cut-out portraits instead.

### Libraries
- **Lenis** `1.1.13` (jsDelivr): smooth scrolling.
- No other JS libraries. The chart, the animations and the i18n are hand-written.

## Working notes

- **Verifying in the browser pane:** when the pane is hidden it doesn't run `requestAnimationFrame` or CSS animations, so screenshots go stale. Verify with JS measurements instead: dispatch `scroll` events by hand, or seek animations with `getAnimations({subtree:true})` and set `currentTime`.
- **Performance:** the client rejected changes that altered the look (removing the card blur, rebuilding the entrance). Look for wins that keep the appearance the same.
- **Commits:** each commit ends with the Co-Authored-By line given in the session. Push to `origin main`.
- **Never commit:** `.taste-skill/`, `shots/`, `.claude/`.
