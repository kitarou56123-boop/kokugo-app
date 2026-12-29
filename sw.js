// ガリ勉：インストールアプリ用。
// アプリ自身のファイルは保存してある版ですぐ開き、新しい版は開いた時に1回だけ確かめる（ver.7.1）。辞書データ（*.bin）と、手書き・カメラの読み取り部品（外部）は一度取ったら保存して使う
const CACHE = "gariben-v483";
const DATA = "gariben-data";   // 辞書データ（*.bin）は名前ごとに中身が変わらないので、別の箱に取っておく
const EXT = "gariben-ext";     // ver.1.24：手書き・カメラの読み取り部品（電波のない所でも使えるように保存）
const EXT_HOSTS = ["huggingface.co", "cdn.jsdelivr.net", "tessdata.projectnaptha.com", "fonts.googleapis.com", "fonts.gstatic.com"];
const isExt = u => EXT_HOSTS.includes(u.hostname) || u.hostname.endsWith(".hf.co") || u.hostname.endsWith(".huggingface.co");
// ver.7.0：更新した直後に電波がなくなっても開けるように、アプリのページは先に取っておく
const SHELL = ["index.html", "spec.html", "bus-credits.html", "manifest.json", "icon-192.png", "icon-512.png"];
self.addEventListener("install", e => { self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(SHELL.map(u => fetch(u, { cache: "no-cache" }).then(r => r.ok ? c.put(u, r) : null).catch(() => {})))).catch(() => {})); });
const OLD_DATA = ["kvg-1.bin","nari-1.bin","nari-2.bin","nari-3.bin","nari-4.bin","chimei-1.bin","chimei-2.bin","chimei-3.bin","chimei-4.bin","chimei-5.bin","chimei-6.bin","chimei-7.bin","chimei-8.bin","benkyo-1.bin","benkyo-2.bin","benkyo-3.bin","benkyo-4.bin","benkyo-5.bin","benkyo-6.bin","benkyo-7.bin","benkyo-8.bin","benkyo-9.bin","benkyo-10.bin","benkyo-11.bin"];   // 新しくした辞書データの古い方（スマホの容量を空けるため消す）
self.addEventListener("activate", e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("gariben-v") && k !== CACHE).map(k => caches.delete(k))))   // ver.2.63：同じ場所の他のアプリ（名刺など）の箱は消さない
    .then(() => caches.open(DATA)).then(c => c.keys().then(rs => Promise.all(rs.filter(r => OLD_DATA.some(n => r.url.endsWith("/" + n))).map(r => c.delete(r)))))
    .then(() => caches.open(EXT)).then(c => c.keys().then(rs => Promise.all(rs.filter(r => r.url.endsWith("/model.fp16.onnx")).map(r => c.delete(r)))))   // ver.3.26：手書きエンジンを軽い版にしたので、前の重い版（15MB）を消す（名刺は使っていない）
    .catch(() => {}).then(() => self.clients.claim())
));
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);
  if (url.origin !== self.location.origin) {
    if (!isExt(url) || e.request.headers.has("range")) return;   // それ以外の外部（Wikipedia・フォームなど）はブラウザに任せる
    // ver.2.65：外部の部品は「中身の見える形（CORS）」で取って保存する。前に保存した中身の見えない形（opaque）は、
    // 「よそと混ざらない」印の付いたページでは使えないので、取り直して入れ替える（電波がない時だけ前の物を使う）
    const getCors = () => fetch(new Request(e.request.url, { mode: "cors", credentials: "omit" }));
    e.respondWith(caches.open(EXT).then(c => c.match(e.request.url).then(hit => {
      if (hit && hit.type !== "opaque") return hit;
      return getCors().then(res => {
        if (res.ok) { c.put(e.request.url, res.clone()).catch(() => {}); return res; }
        return hit || res;
      }).catch(() => hit || fetch(e.request).then(res => {
        if (res.ok || res.type === "opaque") c.put(e.request.url, res.clone()).catch(() => {});
        return res;
      }));
    })));
    return;
  }
  if (/\.(bin|webp)$/.test(url.pathname)) {               // 辞書データと季節の木の絵（ver.7.0。絵を直す時は名前を変える）：保存してあればそれを使う（通信しない）
    e.respondWith(caches.open(DATA).then(c => c.match(e.request).then(hit => hit || fetch(e.request).then(res => {
      if (res.ok) c.put(e.request, res.clone());
      return res;
    }))));
    return;
  }
  // ver.7.1（作り手の案：オープニングの後は通信しない）：アプリのページは保存してある版ですぐ開く。
  // 新しい版は、ページが開いた時に自分で確かめて取り直す（index.html の ver.6.15。cache:"no-cache" の印付き＝ここを通って保存される）。
  // sw.js が変わった時も install で全部取り直すので、道は2つある。引っぱって更新・開き直し（印付き）の時は、今まで通り先にネットを見る（3秒で保存版）
  const root = new URL("./", self.location).pathname, name = url.pathname === root ? "index.html" : url.pathname.startsWith(root) ? url.pathname.slice(root.length) : "";
  const shell = SHELL.includes(name), key = shell ? new URL(name, self.location).href : e.request;
  const out = r => e.request.mode === "navigate" ? isolate(r) : r;
  const fresh = /^(no-cache|reload|no-store)$/.test(e.request.cache);
  const saved = () => caches.open(CACHE).then(c => c.match(key, { ignoreSearch: true }));
  let store = Promise.resolve();
  const net = () => fetch(shell ? key : e.request, { cache: "no-cache" }).then(res => {
    if (res.ok) { const copy = res.clone(); store = caches.open(CACHE).then(c => c.put(key, copy)); }
    return res;
  });
  if (shell && fresh && e.request.mode !== "navigate") { const n = net(); e.respondWith(n); e.waitUntil(n.then(() => store).catch(() => {})); return; }   // 新しい版の確かめ：古い保存版を返さない
  if (shell && !fresh) {
    const p = saved().then(hit => hit || net());
    e.respondWith(p.then(out)); e.waitUntil(p.then(() => store).catch(() => {}));
    return;
  }
  const n = net(), back = () => saved().then(r => r || caches.match("index.html"));
  e.respondWith(new Promise(resolve => {
    let done = false;
    const give = r => { if (!done && r) { done = true; resolve(out(r)); } };
    const t = setTimeout(() => back().then(give), 3000);
    n.then(r => { clearTimeout(t); give(r); })
     .catch(() => { clearTimeout(t); back().then(r => { if (r) give(r); else if (!done) { done = true; resolve(Response.error()); } }); });
  }));
  e.waitUntil(n.then(() => store).catch(() => {}));
});
// ver.2.65：アプリ本体に「よそと混ざらない」印を付ける。これで読み取りの部品がスマホの頭脳（CPU）をいくつも同時に使える（手書き・カメラが速くなる）。
// credentialless は、外部の部品をログイン情報なしで取るだけなので、今まで通り読み込める。分からない機種（iPhone の Safari など）は印を無視して今まで通り
function isolate(r) {
  if (!r || r.type === "opaque" || r.type === "error" || r.status === 0) return r;
  const h = new Headers(r.headers);
  h.set("Cross-Origin-Opener-Policy", "same-origin");
  h.set("Cross-Origin-Embedder-Policy", "credentialless");
  return new Response(r.body, { status: r.status, statusText: r.statusText, headers: h });
}
