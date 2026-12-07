// Captures a page with headless snap Chromium over the DevTools protocol, waiting real time so map tiles load (the
// --screenshot flag fires too early). Usage, from the repo root with the site served on :8765:
//   node tools/cdp_shot.mjs <url> <out.png> <width> <height> <scale> <waitMs> [clipSelector]
// The dashboard shots: node tools/cdp_shot.mjs "http://localhost:8765/playground/#overview" shot.png 1600 753 2 9000
//                 and: node tools/cdp_shot.mjs "http://localhost:8765/playground/#overview" map.png 1600 1000 2 9000 ".map-card"
import { spawn } from 'node:child_process';
const [url, out, W, H, S, wait, sel] = process.argv.slice(2);
const port = 9300 + Math.floor(Math.random() * 500);
const prof = process.cwd() + '/.taste-skill/chrome-cdp-' + Date.now();
const ch = spawn('/snap/bin/chromium', ['--headless=new', '--no-first-run', '--hide-scrollbars', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, `--window-size=${W},${H}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let tabs;
for (let i = 0; i < 60; i++) { try { tabs = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); if (tabs.length) break; } catch {} await sleep(250); }
const ws = new WebSocket(tabs.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(r => ws.onopen = r);
let id = 0; const pend = {};
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend[d.id]) { pend[d.id](d.result); delete pend[d.id]; } };
const cmd = (method, params = {}) => new Promise(r => { pend[++id] = r; ws.send(JSON.stringify({ id, method, params })); });
await cmd('Emulation.setDeviceMetricsOverride', { width: +W, height: +H, deviceScaleFactor: +S, mobile: false });
await cmd('Page.enable'); await cmd('Runtime.enable');
await cmd('Page.navigate', { url });
await sleep(+wait);
let clip;
if (sel) {
  const r = await cmd('Runtime.evaluate', { expression: `JSON.stringify((()=>{const b=document.querySelector(${JSON.stringify(sel)}).getBoundingClientRect();return {x:b.left,y:b.top,width:b.width,height:b.height}})())`, returnByValue: true });
  clip = { ...JSON.parse(r.result.value), scale: 1 };
}
const shot = await cmd('Page.captureScreenshot', { format: 'png', ...(clip ? { clip } : {}) });
(await import('node:fs')).writeFileSync(out, Buffer.from(shot.data, 'base64'));
console.log('saved', out, clip ? JSON.stringify(clip) : '');
ws.close();
// the snap sandbox won't let us signal Chromium: ask it to close itself
const v = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(), bw = new WebSocket(v.webSocketDebuggerUrl);
await new Promise(r => bw.onopen = r); bw.send(JSON.stringify({ id: 1, method: 'Browser.close' })); await sleep(300); process.exit(0);
