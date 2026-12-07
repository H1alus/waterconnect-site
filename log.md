# Log

The major changes to the site, newest at the bottom. Each entry gives the date, what changed and, where there is one, the commit. Add an entry for every major change; small tweaks don't need one.

## 2026-12-03

### First version (`5db86a3`, `84bf66d`)
- **Brief and stack:** the presentation site for Water Connect, built from the pitch PDF with taste-skill (product page, tech). Brand colours `#0e0637`, `#24aacc`, `#f4f7f9`, `#aab7c4`; the logo comes from `logo.jpeg` / `logo.svg`.
- **Look:** glassmorphism on the navy ground, with the client's `.glass-card` recipe adapted to the brand. Cards are seamless, with no white border.
- **Bar:** floating and centred, after pindaco.it. On narrow screens the open menu spans edge to edge.
- **Removed at the client's request:** the demo request, the "View the dashboard" link and the Modules dropdown. Added Contact us at top right and "Here's how to reach us" at the end.
- **Entrance (pindaco-style):** a drop falls into the water, the water rises and dissolves, and the submerged part turns into the logo's outline. WATER CONNECT then appears (Open Sauce One Bold, WATER cyan, CONNECT white) and flies into the bar, on every load.
- **Content:** "From source to tap" in glass lettering. The site was translated into English, using full-resolution images from Canva.
- **Scroll:** scroll-craft engine; the roadmap is pinned and the sensor flies from the statement into it. The build was logged in the scroll-craft registry.

### Scroll and visuals (`eb0ef17` → `19c7a86`)
- **Scroll:** scroll-driven motion on every section. The module photos load up front, not during scrolling.
- **Vector background:** the background light orbs are now vectors (SVG) instead of PNGs.
- **Chart:** the market chart is rebuilt in JS/HTML/CSS and scales to any width. Bars grow from 0, left to right, as soon as the chart shows.
- **Cyan and alignment:** cyan only in the chart's box, not across the whole section. Module and team cards are aligned.

### Phones and Pages (`eb16691`)
- **Roadmap on phones:** under 640px it isn't pinned, so all four stages show (S4 used to stay hidden).
- **Pages:** added `.nojekyll` for GitHub Pages.

### Layout (`2ab6f61` → `17cba16`)
- **Bar and footer:** the bar hides with a light bounce at the footer. The big plain "Water Connect" was replaced by the WATER CONNECT lockup in the brand colours, as wide as the page lines.
- **Type and centring:** larger type overall; section heads centred. Below 1024px, stacked text is centred too.
- **Image cards per width:** on tablet the module cards lie sideways and the team sits four across.
- **Problem section:** the photos are static. The facts read number left, phrase right.

### "From source to tap" and the roadmap (`1f7b0b5` → `3123dde`)
- **Glyphs:** the glass fill now reaches the tail of the "p".
- **Effect:** a watery effect driven by scroll instead of the pointer. The SVG filter turned out grainy and heavy, so it was replaced by a GPU sway (two lines moving in opposite directions).
- **Roadmap rail:** it ends exactly on the S4 dot.
- **Smoothness:** Lenis smooth scrolling. The rider moves by transform only. The section lights flow across section edges, so the background has no seams.

### Performance attempt, reverted (`36607fe` → `8dcedea`)
- **Tried:** the entrance rebuilt as GPU layers and the card blur removed.
- **Reverted at the client's request:** the drop no longer met the splash, and the cards lost their glass. Lesson: optimise without changing the look.

### Light theme (`511bcbd`, `d12951d`)
- **Bar:** keeps its glass over the market chart too.
- **Light palette:** ground `#f4f7f9`, navy ink, accent text `#0f7f9e`, white glass.
- **Sun/moon switch:** to the right of Contact us, remembered on this browser. The site stays dark by default.
- **Roadmap dots:** S1–S4 are solid cyan and glow when reached, the same in both themes.
- **Chart in the light theme:** white glass box with cyan bars.

### Text and language (`f691ff1`, `eaa7831`)
- **Footer:** "Smart IoT Monitoring Solution for Pollution & Leak Detection".
- **Italian translation:** an IT/EN switch in the bar. Visible text, alt text, ARIA labels, title and description are all translated. English stays the default and the choice is remembered.

### Team and docs
- **Portrait:** Vincenzo Altomare's new photo, with corrected contrast and the background removed (supplied by the client).
- **Docs:** added `CLAUDE.md` (skills, site structure, repo) and this `log.md`.

### Product names
- **Modules:** Poseidon, Echo and Hygea are set as names (Open Sauce One Bold, cyan, 30–42px) instead of small labels.
- **Olympus:** the dashboard's name sits above its heading, in the same face, larger. The head now sits 32px above the dashboard shot (it was 96px).

### Section snapping
- **Snap to centre:** when scrolling stops, the page settles with the nearest section (or screen, for two-screen sections) centred. A short flick moves on to the next section. The roadmap keeps free scrolling while it is pinned. Nav links land on the same stops.

### Sensor in SVG
- **Vector sensor:** the device is redrawn as `img/device.svg` and used in the hero, the roadmap and the rider. `device.png` stays as the reference.
- **Redesign:** the first version used blur filters (grainy) and loose proportions. It is now generated by `tools/device_svg.py` on two skewed planes (front +6deg, side -14deg), so every detail sits centred in its face's perspective. Gradients only, no filters. Skeuomorphic: raised ring button with a concave disc, recessed port and vents, and a recessed LED lens in a muted cyan instead of the bright blue glow.
- **Top edge and logo:** the top now ends in a crisp specular rim with a thin crease into the front and side, so it reads as a separate face. The Water Connect drop logo is inlaid at the centre of the ring button.
- **Logo in the dish:** the logo is debossed into the button's concave disc (light lip below, dark edge above). The dish's tint and top-to-bottom shading are laid over it, clipped to its shape, so it darkens and curves with the surface instead of sitting on top.
- **Firmer and squarer:** the logo is more solid (lighter dish shading over it). The body is more rectangular: a flatter side (-14deg instead of -18.7deg), so a thinner top; tighter corners; and crisper edges (narrower bevel bands).
- **Vivid logo:** on the sensor the logo's colours are about 15% brighter and more saturated. The dish shading over it is lighter, and the grey tint is gone.
- **Ring shadow:** the button's cast shadow is smaller (offset 1/3px instead of 3/7px), with a soft fading edge, in the body's dark grey instead of near-black.

### Module cards
- **Centred titles:** in the Poseidon, Echo and Hygea cards the name and its heading are centred.

### Entrance drop in the light theme
- **Water blue:** on the light ground the entrance drop looked grey (its base is a translucent navy). In the light theme it now fills with water blue, with a deeper blue rim and glow; the dark theme is unchanged.

### Roadmap rail (removed)
- **Rail between the dots:** the S1–S4 line stops 6px short of each circle's edge (a mask measured from the dots) instead of running through them. The lit part fills by clip-path, and its glow is painted inside the line's box so the mask doesn't cut it.
- **Removed:** the client preferred no line at all, so the S1–S4 rail is gone (CSS and the JS that measured it). The dots still light up as the stages pass.

### Snapping only where it fits
- **Off on short screens:** snapping now runs only when every section's content fits on screen below the bar (per screen, for the two-screen ones). On phones and short windows the page scrolls freely, so nothing is cut off at a snap stop.

### Phone menu
- **Bar unchanged when open:** the IT/EN and sun/moon switches stay on the WATER CONNECT row, and the cross sits exactly where the menu button was. Only Contact us moves, to the foot of the sheet. A reserved scrollbar gutter below 1024px stops the row shifting when the page scroll locks.
- **Animation:** the sheet rolls down from the bar, the four words follow one after another, Contact us rises from the foot, and the menu/cross icon turns in. Closing plays it backwards. No animation under reduced motion.

### Tab title
- **Just the name:** the browser tab reads "Water Connect" in both languages (the Italian title entry was dropped).

### Fixes
- **Logo link to the top:** clicking WATER CONNECT in the bar (or the footer lockup) scrolled to the bottom. The snap stop for the top is 0, and `0 || last` fell through to the last stop; it now checks for undefined.
- **Sensor clear of "See the roadmap":** on desktop the sensor parked in the statement section sat on the link. Its dock moved up (top 30%) into the space right of "to tap".
- **Footer lockup no longer overlaps:** the big WATER CONNECT lockup had a parallax shift of up to 60px downward, which pushed it onto the footer links at the end of the page. The parallax is removed.

### Light orbs follow the cursor
- **Dynamic light:** with a mouse, when the cursor is over an orb's bright core, the light leans toward the pointer (up to 28% of the distance), stretches along that direction (up to 20%) and brightens (up to 45%). It eases back when the cursor leaves. Off the orbs nothing lights up; there is no glow following the cursor. Off on touch screens and under reduced motion.
- **Orbs, take two:** the first version barely moved the light (it read as a turn) and looked wrong in Firefox, because of CSS transforms with transform-box on SVG shapes. It is now drawn with the SVG `transform` attribute in the orbs' pixels, which renders the same in Firefox and Chrome. It is stronger too: the light drifts up to 55% of the way toward the cursor, stretches 40%, and responds across 80% of its radius. The easing doesn't depend on frame rate. Checked in headless Firefox: the effect applies on hover and clears after.

### Entrance on scaled displays
- **Name in step with the drawing:** the name (3.4 s) and the flight (5.2 s) ran on fixed timers while the drop, the water and the logo fill are CSS animations. On a laptop with display scaling the first paint is slow, so the CSS animations started late and WATER CONNECT came in over the water and the still-unfilled logo. The name now follows the logo's last fill (+0.4 s) and the flight follows the end of the name's reveal (+0.9 s). The timers remain only for a hidden tab, plus a 12 s backstop. Checked in Firefox at 150% scaling (1280x720 CSS): water gone at 2.0 s, logo filled at 2.7 s, name 3.1 to 4.1 s, flight at 5.0 s.
- `will-change: transform` is off the intro lockup (the animations still composite while they run).
- **Orbs, take three (stretch only):** the client wanted no pull toward the cursor and no turning. An orb under the cursor now just stretches along the direction the cursor moves: more the faster it moves (up to 55% longer, 22% narrower), round again when the cursor stops or leaves. No drift and no brightening. The axis follows the smoothed motion, so a reversal passes through round instead of swinging. Checked in headless Firefox: a horizontal sweep stretches horizontally (rotation 0), and nothing stays transformed afterwards.
- **Orbs, final (brighten only):** no movement at all. With the cursor over an orb's core (70% of its radius), that light grows up to 30% brighter, easing in and out. Checked in headless Firefox: opacity 0.55 → 0.705 on the core, back to 0.55 away, never a transform.

### Short desktop screens
- **Sections grow instead of cutting:** from 1280px wide the kit fixed each section to exactly its screens, so on a short window (a laptop with display scaling, 1782x776) content was cut (the dashboard card) or overlapped (the footer's lockup over its tagline). From 1280px up, as already below it, a section keeps at least its screens and grows when its content needs more. On screens where everything fits, nothing changes (1440x900 is unchanged).
- **Dashboard fits two screens again:** its first half needed 834px of the 708 a 900px screen leaves (the screenshot ran the full line width), and the square map made the second half 620px. The screenshot is now only as wide as fits the screen's height (about 450px tall at 900px high), and the map is 4:3 on desktop. The section is back to 1800px at 1440x900, so snapping stays on.
- **Footer lockup:** capped at 13vh, which only applies on short screens.

### Reload, replay, interactive chart
- **Reload opens at the top:** `history.scrollRestoration = 'manual'`, any `#section` dropped from the address, and a scroll to the top before paint and again at load. A reload always starts on the first screen, with the entrance.
- **Animations replay:** the sensor's flight, the stage lighting and the dashboard tilt were already tied to the scroll position, so they run backwards and forwards. The market bars ran only once; now they drop back to zero whenever the chart is wholly off screen and grow again each time it comes back.
- **Interactive chart:** pointing at a year (mouse, or a tap on touch) or using the arrow keys (Home/End, Esc) picks its bar. The other bars and years dim, and a card over the bar shows the year, the value and the change on the year before, in English or Italian. A polite live region reads it to screen readers. The figure is now `role="group"` and focusable.
- **No figures on the bars:** the number above each bar is gone. The value now shows only in the card when a year is picked.

### Material version (`/material/`)
- **A second version of the site in Material Design 3**, at `material/index.html`, served on GitHub Pages at `/waterconnect-site/material/`. Same content, Italian translation and images (`../img`); the main site is untouched.
- **Design:** an M3 tonal scheme from the brand cyan (primary), the logo green (tertiary) and the navy (dark surfaces), in dark and light. Roboto Flex on the M3 type scale, M3 shapes (12/16/28 px). The top app bar takes the container tone on scroll, and phones get the M3 navigation bar at the foot. Filled, tonal, outlined and text buttons, chips, filled and elevated cards, state layers and ripples. The statement sits in a tertiary band, the roadmap is a vertical stepper whose stages light as they reach mid-screen, and the market chart has an M3 plain tooltip (hover, tap, arrow keys).
- **Shared with the main site:** the theme and language choices (`wc-theme`, `wc-lang`), the reload-to-top, and content that rises in and replays on every visit. No entrance animation, Lenis or snapping. The footer links back to the main version.

### PNG logo re-cropped
- **Centred and whole:** `favicon.png` (the browser tab icon, also used by `/material/`) and `img/logo-mark.png` cut off the left side of the drop (a straight edge where the waves should round off), and the tip touched the top. Both are regenerated from `img/logo-mark.svg`: the drop is symmetric about its box centre, so the favicon is the 56px-tall drop centred in 64×64 (13px each side, 4px top and bottom), and `logo-mark.png` is the whole drop cropped tight (197×288).

### Light in the cards; Material version removed
- **The orbs belong to the cards:** the light orbs scattered on the page background are gone. Every glass card now carries its own light orb behind its frost, as part of the card's CSS (`::before` orb, `::after` frosted fill with the backdrop blur, in the card's own layer). Any new card shows the light and the glassmorphism with no extra markup. Colours cycle cyan / green / blue, each in a different corner; hover brightens the light. The glows behind the sensor stay.
- **Material version deleted:** `material/` is removed at the client's request; work continues on the glass site only.

### "From source to tap" cleaned up
- **No white edge:** the 1px light outline (`-webkit-text-stroke`) around the glass letters is gone in both themes. The letters keep the cyan-to-white fill, the sheen and the glow.
- **Sensor clear of the words:** on desktop the parked sensor overlapped the "e" of "source", and at 1920x1080 it also overlapped "See the roadmap". Its spot is now measured from the lettering size (top at 1.2× the type size, height under one type size), so it sits right of "to tap", between "source" and the link. Checked at 1024x768, 1280x800, 1440x900 and 1920x1080.

### Landscape story (`#paesaggio`)
- **New section after the dashboard:** "Better water, a healthier landscape" / "Acqua migliore, un territorio più sano". The client's clay diorama of a valley improves step by step as you scroll: Poseidon makes the water clearer, Echo means less water lost (the land turns green, spreading out from the water), Hygea puts the quality on record (trees grow), Olympus puts the whole network in view (the flowers bloom in three clusters). The copy talks about water rather than a river, and keeps the claims measured.
- **Animated with GSAP ScrollTrigger** (3.12.5, cdnjs): one timeline scrubbed over a scroll-craft pin of four screens. It runs crossfades, a glint across the clean water, a radial mask for the green, `back.out` growth for trees and flowers, and gentle zooms. The step in view becomes a glass card and its words come in; under reduced motion only the crossfades remain. Without GSAP the finished valley shows, still.
- **Layouts:** two columns on desktop; on short desktop windows (under 760px tall) two columns with only the active step; below 1024px heading, scene and the active step.
- **Assets:** the 9 MB of PNGs became 564 KB of WebP in two sizes (`img/story/`).
- Checked in Firefox at 1440x900 (dark), 1280x720 (light) and 500px wide; Italian and console checked in Chromium; layout check shows only the expected pin flags.
- **Pacing, no bounce:** the view no longer zooms in and out (it read as bouncing). It now drifts slowly closer over the whole story, one way only (1 → 1.04). The trees and flowers grow with plain ease-outs, no overshoot. The timeline is four equal acts, each followed by a rest on its finished state, and the step's text changes as its act starts, so words and picture move together. The pin is 5 screens (was 4), with a lighter scrub (0.4). Checked in Firefox across 11 points of the pin: each act finishes inside its stretch and the zoom only grows.

## 2026-12-07

### Landscape story: vector layers and snapping on each act
- **SVG layers:** the nine story layers are now SVG traced from the client's PNGs with Inkscape (`tools/story_svg.py`), replacing the WebPs. Each one is a 96-colour trace that follows the original (shapes, texture, highlights), clipped to the alpha outline, with a 1.5px blur that melts the colour steps (0.7px on trees and flowers, traced at 2x). Coordinates rounded to 0.1 bring the set to about 3.6 MB gzipped. A smoothed, simplified "glossy" version was tried and rejected by the client in favour of matching the original.
- **Snapping on the story:** the scroll now settles at the start, at the end of each act (in the rest that follows it) and at the end of the pin, so it never stops on a half-done transition. The stops come from the timeline's constants (`data-snap`), and work on short screens too, where the rest of the page scrolls freely.

### Landscape story: Material-style layers
- **Flat Material look:** at the client's request the nine story layers are now flat Material-style SVG, derived from the 96-colour trace. Each material (sand, cliff, grass, leaves, water, rock, petals) is a flat shape in three tones (shade, base, light) taken from its real colour, so the dry valley stays olive and sand; rocks use Material grey. Highlights are flat white shapes, and an elevation shadow sits under the land, trees and flowers (not under the water, which lies on the land).
- **Weight:** about 220 KB for all nine layers (the 96-colour trace was about 3.6 MB gzipped). Made by `tools/story_material.py`.

### PNG renders instead of live SVG
- **Scroll performance:** the story layers and the sensor were drawn as live SVG, which made scrolling heavy. The page now loads PNG renders of them (Inkscape): the story layers at 1536px plus -768 copies (srcset), the glint mask from `water-clean-768.png`, and the sensor as `img/device-render.png` at 2x. The SVGs stay as the sources; the look is unchanged.

### Entrance on GSAP
- **One timeline:** the entrance now runs as a single GSAP timeline (GSAP 3.13.0 with CustomEase) instead of CSS keyframes chained by `animationend` and timers. Same plan and look as before: the same timings and the same curves (the CSS cubic-beziers as CustomEases), from the drop's fall to the flight onto the bar.
- **Why:** GSAP slows its clock instead of skipping when the first frames are slow, so on scaled laptop displays every step still lands in order. The flight is measured from the bar's logo as it starts; a click or a key seeks straight to it.
- GSAP and ScrollTrigger moved from 3.12.5 to 3.13.0 (the landscape story is unchanged).

### Landscape story: no green spot, muddy water
- **No green spot at the start:** the green layer's radial mask began at `--g: 0`, which still showed a 14% disc of green in the middle of the dry valley. It now starts at −15 (fully hidden) and grows from there.
- **Dirty water looks dirty:** the murky water was grey; it's now mud brown in three tones with dull highlights (`water-dirty.svg` and its PNG renders).

### Snapping: one swipe, one step
- **Easier to land on each stop:** the snap used to wait for the wheel to go quiet, but a trackpad's momentum keeps sending events for a second or more, so the snap came late or got cut off and the page stopped half way (in the story, on a half-done transition). Now the first movement of a wheel or trackpad gesture glides straight to the next stop (next section, or the next act of the story), and the rest of the gesture is ignored until the glide is done and the wheel is still. Tall screens and the roadmap still scroll freely inside; touch, keys and the scrollbar keep the settle-after-scroll snapping. Checked in Firefox with simulated trackpad swipes: each swipe moved exactly one stop, down and back up.

### Story: lands on "Today", clearer "Today" tag
- **No skipping the first act:** scrolling down into the story from a free stretch (short screens, where snapping is off outside the story), momentum could carry past its first stop, so the first step jumped to the second act. Entering the story now always lands on "Today" first. Checked in Firefox at 1366x700 and 1440x900.
- **"Today" tag:** no longer small grey mono capitals. It's set like the module names (Open Sauce One, 22px) in a muddy amber with a glowing dot, so it reads as the problem the solutions answer.
- **No dot before "Today":** removed at the client's request; the amber tag stays.

### Olympus playground demo
- **New page `playground/`:** the client's Olympus dashboard demo (map, node detail, Athena AI, alert centre, illustrative live data), with its script kept as delivered and its look rewritten in the site's glass: the brand palette (also in the charts, markers and map style), IBM Plex and Open Sauce for names, seamless frosted cards, a link back to the site. It stacks and scrolls below 1180px and goes to one column on phones.
- **Background instead of lights:** the ground is a tile of the Water Connect logo in outline with water doodles (drops, waves, sensor pings, pipes; `tools/playground_pattern.py`), which the frost blurs into a soft texture under each card. The card lights were cut down to a faint corner hint, at the client's request.
- **Link on the site:** "Olympus playground demo" in the bar (short "Olympus demo" between 1024 and 1279px), in the phone menu and in the footer, with the Italian entries.

### Top bar lights; a lighter playground
- **Bar lights:** one light at each end of the bar, its centre on the edge, so the glow reaches in from the ends and the links stay clear (it used to be three lights, one behind the words). Blue behind the logo and green at the far end in the dark theme; the light theme now has them too (cyan and green over a thinner frost), where before the white frost hid them.
- **Playground:** presentation mode is gone (button, P key, `?present`), and the small secondary lines (subtitles, KPI footnotes, alert and risk details, card notes, counts) are hidden, leaving fewer words on screen.

### Phone scrolling snaps hard
- **Touch snapping:** Lenis now follows touch too (`syncTouch`), so the page decides where a swipe lands the moment the finger lifts: a swipe over 24px, or a quick flick, glides in .55 s to the next stop; a nudge goes back. Before, phones scrolled natively and snapping was mostly off there.
- **Tall screens:** a section taller than the screen scrolls with momentum inside, but always stops on its edge before the next swipe moves on, so nothing is skipped. The story moves act by act.
- Tested with simulated swipes at phone width: every swipe lands on a section's start (or a tall section's end), all the way to the footer and back.

### Doodle ground on the site
- **Background:** the site now has the playground's ground: the Water Connect logo in outline with water doodles, a seamless tile behind every section. The glass cards frost it into a soft texture, and between them the drawing stays readable.
- **Light theme:** its own tile in the light theme's deeper cyan and green, so it reads on the off-white.
- The generator became `tools/doodle_pattern.py`, writing `img/doodles-dark.svg` and `img/doodles-light.svg`; the playground uses the same dark tile.
- **Footer on solid ground:** the closing footer has the page colour, solid, without the doodles (navy, or off-white in the light theme).

### Playground on phones: menu and a map view
- **Menu:** under 1180px the top bar is just the Olympus mark and a menu button; the menu rolls down inside the same glass card, like the site's bar, with the views, Map and the way back to the site. The row of icons is gone.
- **Map in its own view:** the map no longer sits in the overview on small screens (it caught the scroll); it has its own Map view at full height, framed on the nodes. Tapping a node or an alert opens it there, with the node's panel over the bottom of the map. Desktop is unchanged.

### Phone snapping only where it helps
- Hard touch snapping now works only in the landscape story and the roadmap (S1–S4); the rest of the page scrolls natively on phones again, as snapping everywhere made it impossible to scroll.

### Playground: fits any desktop, a cleaner map screen on phones
- **Desktop fit:** the dashboard is laid out at a reference size and scaled to fill the window exactly, so it shows whole with no scrolling on any desktop size, display scaling included (checked from 1366x768 at 125% to 2560x1440). The stacked layout is now for narrow or portrait screens only.
- **Map screen on phones:** just the top bar and the map. The context switch and the type and status filters moved behind a Map button inside the map; the map stays framed on the basin.
- **KPIs on phones:** the key figures row shows only on the overview.
- **Thinner doodles:** the doodle lines went from 1.4 to 0.9px and a little fainter (opacity .4 in the dark theme, .34 in the light), so the text reads more easily over them; the playground uses the same tile.
- **Context in the phone menu:** on small screens All contexts / Water bodies / Municipal networks moved into the sections menu, on every screen including the map; picking one closes the menu. The map's filter menu became one solid panel with larger chips, and its Map button turns cyan when open, so they read clearly over the map.
- **Phone top bar and demo controls:** on small screens the top bar is just the view's title (no Powered by Athena, no LIVE clock), and Simulate alert, Pause stream and Reset data moved into the menu, under "Demo". Desktop keeps them as they were.

### Performance pass
- **Images:** every PNG/JPG the page loads now has a WebP twin (story layers lossless, photos and cut-outs at quality 85): about 3.7 MB down to 2.1 MB, same look. Images below the first screen load lazily, the story layers as the section nears.
- **Scroll:** the scroll-driven jobs run together once per frame from one listener, and the roadmap sensor's loop no longer runs on every frame while the page is still.
- **Blur:** 20px instead of 31px on phones, where the frost looks the same and repaints much faster.
- **Loading:** preconnects to the script CDNs, the WATER CONNECT font file preloaded for the entrance, the unused width axis of IBM Plex dropped.
- **Playground:** the map libraries (about 1 MB) load only when the map is shown, which on phones means only when Map is opened; the simulated stream and clock pause in a hidden tab.
- **No top-bar pills anywhere:** Powered by Athena and the LIVE clock are gone on desktop too (with their clock code); the top bar is the view's title and the context switch.
- **Demo controls in the sidebar:** on desktop too, Simulate alert, Pause stream and Reset data left the floating bar over the map and became a "Demo" section of the sidebar, under the views and styled like them (hidden when the sidebar is collapsed).
- **Footer lockup centred:** the big WATER CONNECT in the footer is now centred on the page lines (it sat left whenever its 13vh cap made it narrower than the lines).

### Slower story steps, a roadmap that holds S4, still doodles in the stories
- **Story pacing:** between the landscape story's stops the glide now takes 1.6 s (1.4 s on touch) and eases in and out, so each transition can be watched; moving between sections stays brisk.
- **Roadmap stops:** the roadmap snaps just after each stage lights, S1 to S4, with the same slow glide; S4 is held, and only the next gesture moves on to the market (it used to leave almost as soon as S4 lit).
- **Doodles hold still in the stories:** the doodle ground is now one fixed layer moved by the scroll loop; it follows the page, but stops while the landscape story or the roadmap plays, since their scene doesn't move.

### Playground alerts and the Athena chart on phones
- **Severity glow:** live alerts and alert toasts glow red, amber or green by severity, stronger than the other cards' light.
- **Dismissing alerts:** each live alert has a close button and can be dragged away sideways with a finger (or the mouse); a short drag springs back. A dismissed alert leaves the live feed but stays in the alert centre.
- **Athena on phones:** the anomaly chart was squeezed to a thin strip by its legend; the figures now sit in a 2x2 grid, the legend in a row, and the bars have room to read.
- **Glow fills the alert:** the severity colour now tints each alert's whole background (and the toasts'), instead of glowing on its edge.
- **Close button on toasts too:** the alert notifications that pop up in the corner also have a close button and can be swiped away, like the live alerts.
- **Roadmap on phones:** under 640px the roadmap isn't pinned, so it no longer snaps on touch: it scrolls natively and smoothly, with its stages lighting as they pass. Touch glides into and out of the story are softer too (1 s, eased in and out).
- **Toasts top right:** on desktop the alert notifications now appear in the top right corner and drop in with a small bounce; on phones they stay at the bottom.
- **Serious simulated alerts:** there were no critical alert templates, so the demo never raised one. Each module now has a critical template (a contamination for Poseidon, chlorine lost in the network for Hygea, a burst for Echo), and Simulate alert cycles critical, warning and info, starting with a critical one; it also no longer does nothing when a template didn't fit the node it drew.

### Dashboard section shows the new Olympus
- **New screenshots:** the dashboard section's two pictures now come from the Olympus playground instead of the old Canva shot: the full overview (captured at 1600x753, with a 3200px copy for sharp screens) and a map close-up of its own (the playground's map, cropped on the river valley) instead of a zoom into the full shot. Descriptions updated in English and Italian. `tools/cdp_shot.mjs` retakes them.
- **Fainter doodles:** the doodle tile opacity went down again, to .26 in the dark theme and .22 in the light (site and playground).

### Hero scene
- **New hero picture:** the sensor cut-out gave way to a scene: the story's finished valley in front, with the Olympus dashboard behind it on the left and the sensor on the right, tilted on the diagonals (the sensor at 45°, the dashboard at 135°, against the horizontal axis). The heading and lead stay where they were.
- **Entrance:** once the WATER CONNECT entrance hands the page over, the valley grows in with the same ease as the story's trees, and the dashboard and the sensor rise from behind it.
- Sized from the stage, so the whole scene fits at every width, in both themes.
- **Hero scene tuned:** a bigger dashboard; the dashboard and the sensor closer to the middle and higher against the valley, tilted at 60° (the sensor along /, the dashboard along \), clear of the heading.

### Roadmap pace and the market on desktop
- **Quicker roadmap:** its stage-to-stage glides now take .9 s (they used the landscape story's slower 1.6 s, which felt sluggish over the roadmap's short steps); the story keeps its pace.
- **No more skipping the market:** a trackpad swipe's fading momentum could start a second step after the first and carry past the market; that tail is now swallowed, and on short screens leaving the roadmap's last stage glides to the market instead of scrolling on freely.
- **No lost gestures:** a gesture at the roadmap's first stop could be lost on short screens (the stop was re-measured a few px away from where the page sat); the stepping now allows 8px of slack.

### "Demo" and the node panel order
- **Renamed:** the link to the playground now reads "Demo" in the bar, the phone menu and the footer (in Italian too).
- **Node panel:** on the playground's map, a node's panel shows its Live readings first and the device's hardware details (place, health, last update, battery, signal, energy) after them.
- **Story a little quicker:** the glides between the landscape story's stops went from 1.6 s to 1.15 s (1.4 to 1.05 s on touch), so a swipe made right after the previous one isn't swallowed by a long glide.

### Athena: in the story and its own section
- **Story order:** Poseidon, Hygea, Echo, Athena, Olympus, as in the deck. Poseidon clears the water, Hygea spreads the green, Echo grows the trees, Athena raises the sun, Olympus brings the flowers; the pin grew to 6 screens and snaps after each act.
- **The sun:** drawn in the story's flat style (`tools/story_sun.py`, approved by the client): amber tones, thin rounded-end rays; it rises from behind the hills to a spot clear of every other element.
- **Athena section:** after the dashboard, "The AI engine behind Olympus" with the deck's three capabilities beside a shot of the playground's Athena view; Italian copy included.
