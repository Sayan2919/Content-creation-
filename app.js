// AI Whisper Studio: a static site (no server). Data comes from content/*.json.
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const store = {
  get: (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } },
  set: (k, v) => localStorage.setItem(k, JSON.stringify(v)),
};
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const getJSON = p => fetch(p, { cache: 'no-cache' }).then(r => r.json());
const getText = p => fetch(p, { cache: 'no-cache' }).then(r => r.text());

function toast(msg) { const t = $('#toast'); t.textContent = msg; t.classList.add('on'); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('on'), 1800); }
async function copy(text, what = 'Copied') {
  try { await navigator.clipboard.writeText(text); }
  catch { const ta = document.createElement('textarea'); ta.value = text; document.body.append(ta); ta.select(); document.execCommand('copy'); ta.remove(); }
  toast(what + ' ✓');
}
const hashtagsOf = cap => cap.split('\n').filter(l => l.trim().startsWith('#')).join(' ').trim();
const fmtDur = s => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;

let SITE, LIB, VOICES, BRAND, captions = {};
const posted = () => store.get('posted', {});
const settings = () => store.get('settings', { provider: 'kokoro', kokoroVoice: null, elevenVoice: '', speed: '0.95' });

// ---------- tabs ----------
$$('#tabs button').forEach(b => b.onclick = () => {
  $$('#tabs button').forEach(x => x.classList.toggle('on', x === b));
  $$('.tab').forEach(t => t.classList.toggle('on', t.id === b.dataset.tab));
  location.hash = b.dataset.tab;
  if (b.dataset.tab === 'request') loadRequests();
});

// ---------- library ----------
let filter = 'all';
$$('.filters .chip').forEach(c => c.onclick = () => { filter = c.dataset.f; $$('.filters .chip').forEach(x => x.classList.toggle('on', x === c)); renderLibrary(); });

function renderLibrary() {
  const p = posted();
  const items = LIB.items.filter(i => filter === 'all' || (filter === 'posted') === !!p[i.slug]);
  $('#grid').innerHTML = items.map(i => {
    const cap = captions[i.slug] || '';
    const isPosted = !!p[i.slug];
    const meta = i.type === 'reel' ? `Reel · ${fmtDur(i.duration)} · voice ${esc(i.voice)}` : `Carousel · ${i.slides.length} slides`;
    return `<article class="card">
      <div class="thumb" data-open="${i.slug}"><img src="${i.cover}" alt="${esc(i.title)}" loading="lazy">
        <span class="play">${i.type === 'reel' ? '▶ Play' : '▦ View slides'}</span>
        <span class="badge ${isPosted ? 'posted' : 'todo'}">${isPosted ? 'Posted' : 'Not posted'}</span></div>
      <div class="body">
        <h3>${i.day ? 'Day ' + i.day + ' · ' : ''}${esc(i.title)}</h3>
        <div class="meta">${meta} · made ${esc(i.created)}</div>
        ${i.note ? `<div class="meta" style="color:var(--amber)">${esc(i.note)}</div>` : ''}
        <div class="cap" title="Click to expand">${esc(cap)}</div>
        <div class="btns">
          <button data-copy="${i.slug}">📋 Copy caption</button>
          <button data-tags="${i.slug}"># Copy hashtags</button>
          ${i.type === 'reel'
            ? `<a class="btn" href="${i.video}" download="${i.slug}.mp4">⬇ Video</a><a class="btn" href="${i.cover}" download="${i.slug}-cover.png">⬇ Cover</a>`
            : `<button class="wide" data-dlslides="${i.slug}">⬇ Download all slides</button>`}
          <button class="wide" data-post="${i.slug}">${isPosted ? '↩ Mark as not posted' : '✓ Mark as posted'}</button>
        </div>
      </div></article>`;
  }).join('') || '<p class="muted">Nothing here yet.</p>';
}

$('#grid').addEventListener('click', e => {
  const t = e.target.closest('[data-copy],[data-tags],[data-post],[data-open],[data-dlslides],.cap');
  if (!t) return;
  const d = t.dataset;
  if (t.classList.contains('cap')) return t.classList.toggle('open');
  if (d.copy) return copy(captions[d.copy], 'Caption copied');
  if (d.tags) return copy(hashtagsOf(captions[d.tags]), 'Hashtags copied');
  if (d.post) { const p = posted(); p[d.post] = !p[d.post]; store.set('posted', p); return renderLibrary(); }
  if (d.dlslides) { const it = LIB.items.find(i => i.slug === d.dlslides); it.slides.forEach((s, n) => setTimeout(() => { const a = document.createElement('a'); a.href = s; a.download = `${it.slug}-${n + 1}.png`; a.click(); }, n * 400)); return; }
  if (d.open) {
    const it = LIB.items.find(i => i.slug === d.open);
    $('#playerBody').innerHTML = it.type === 'reel'
      ? `<video src="${it.video}" poster="${it.cover}" controls autoplay playsinline></video>`
      : `<div class="slides">${it.slides.map(s => `<img src="${s}">`).join('')}</div>`;
    $('#player').showModal();
  }
});
$('#player').addEventListener('close', () => { $('#playerBody').innerHTML = ''; });

// ---------- request ----------
const IDEAS = ['What is a token?', 'What is MCP?', 'Prompt vs context', 'Fine-tuning vs RAG', 'What are embeddings?', 'Multi-agent systems', 'AI agents at work: 5 real uses', '2026 Wrapped: biggest AI shifts', 'How to write a good prompt', 'Open vs closed AI models'];
function voiceOptions(sel) {
  const s = settings();
  const opts = VOICES.voices.map(v => `<option value="${v.id}">${esc(v.name)} — ${esc(v.description)}</option>`);
  if (s.provider === 'elevenlabs' && s.elevenVoice) opts.unshift(`<option value="elevenlabs:${esc(s.elevenVoice)}">ElevenLabs — ${esc(s.elevenVoice)}</option>`);
  sel.innerHTML = opts.join('');
  sel.value = s.provider === 'elevenlabs' && s.elevenVoice ? 'elevenlabs:' + s.elevenVoice : (s.kokoroVoice || VOICES.default);
}
function requestData() {
  const f = new FormData($('#reqForm'));
  return Object.fromEntries([...f.entries()].map(([k, v]) => [k, String(v).trim()]));
}
function requestText(d) {
  return `Please make new content for @the.a.i.whisper.\n\nTopic: ${d.topic}\nFormat: ${d.format}\nLength: ${d.length}\nVoice: ${d.voice} (speed ${settings().speed})` +
    (d.details ? `\n\nWhat to cover:\n${d.details}` : '') + (d.notes ? `\n\nNotes:\n${d.notes}` : '') +
    `\n\nSame style as the other Reels: dark purple design, animated diagrams, cover image and caption with 5 hashtags. Add it to the AI Whisper Studio repo.`;
}
$('#reqForm').onsubmit = e => {
  e.preventDefault();
  const d = requestData();
  const q = new URLSearchParams({ template: 'reel-request.yml', title: `Reel: ${d.topic}`, topic: d.topic, details: d.details, format: d.format, length: d.length, voice: `${d.voice} (speed ${settings().speed})`, notes: d.notes });
  window.open(`https://github.com/${SITE.githubOwner}/${SITE.githubRepo}/issues/new?${q}`, '_blank');
};
$('#copyReq').onclick = () => { if (!$('#reqForm').reportValidity()) return; copy(requestText(requestData()), 'Request copied, paste it to Claude'); };

let reqLoaded = false;
async function loadRequests() {
  if (reqLoaded) return; reqLoaded = true;
  const box = $('#reqList');
  const repoUrl = `https://github.com/${SITE.githubOwner}/${SITE.githubRepo}/issues`;
  try {
    const r = await fetch(`https://api.github.com/repos/${SITE.githubOwner}/${SITE.githubRepo}/issues?labels=content-request&state=all&per_page=50`);
    if (!r.ok) throw new Error(r.status);
    const list = await r.json();
    box.innerHTML = list.length ? list.map(i => `<a class="req" href="${i.html_url}" target="_blank" rel="noopener"><span>${esc(i.title)}</span><span class="st ${i.state}">${i.state === 'open' ? 'Waiting' : 'Made'}</span></a>`).join('')
      : '<p class="muted">No requests yet. Send your first one!</p>';
  } catch {
    box.innerHTML = `<p class="muted">Couldn't load the list here (this happens if the repo is private).</p><a class="btn" href="${repoUrl}" target="_blank" rel="noopener">Open requests on GitHub</a>`;
  }
}

// ---------- voices ----------
function renderVoices() {
  const cur = settings().kokoroVoice || VOICES.default;
  $('#voiceGrid').innerHTML = VOICES.voices.map(v => `<div class="voice ${v.id === cur ? 'sel' : ''}">
    <b>${esc(v.name)} ${v.id === cur ? '<span class="small" style="color:var(--green)">· default</span>' : ''}</b>
    <span class="muted small">${esc(v.description)} · <code>${v.id}</code></span>
    <audio controls preload="none" src="${v.sample}"></audio>
    <button class="btn" data-voice="${v.id}" ${v.id === cur ? 'disabled' : ''}>${v.id === cur ? 'Selected' : 'Use this voice'}</button></div>`).join('');
}
$('#voiceGrid').addEventListener('click', e => {
  const id = e.target.dataset?.voice; if (!id) return;
  const s = settings(); s.kokoroVoice = id; s.provider = 'kokoro'; store.set('settings', s);
  renderVoices(); voiceOptions($('#reqVoice')); fillSettings(); toast('Default voice saved');
});
document.addEventListener('play', e => $$('audio').forEach(a => a !== e.target && a.pause()), true);

// ---------- branding ----------
function renderBranding() {
  $('#pics').innerHTML = BRAND.profilePics.map((p, n) => `<figure><img src="${p}" alt=""><a class="btn" href="${p}" download>⬇ Option ${'AB'[n]}</a></figure>`).join('');
  $('#names').innerHTML = [['Username', SITE.handle.replace('@', '')], ['Display name', BRAND.displayName], ['Category', BRAND.category]]
    .map(([k, v]) => `<div class="kv"><span>${k}</span><b>${esc(v)}</b><button class="btn" data-c="${esc(v)}">Copy</button></div>`).join('');
  $('#tags').innerHTML = Object.entries(BRAND.hashtags).map(([k, v]) => `<div class="kv"><span>${k}</span><span style="color:var(--text)">${esc(v)}</span><button class="btn" data-c="${esc(v)}">Copy</button></div>`).join('');
  $('#bios').innerHTML = BRAND.bios.map((b, n) => `<div class="bio"><b>Option ${n + 1}${n === 0 ? ' (recommended)' : ''}</b>${esc(b)}<button class="btn" data-c="${esc(b)}">Copy bio</button></div>`).join('');
}
$('#branding').addEventListener('click', e => { const c = e.target.dataset?.c; if (c != null) copy(c); });

// ---------- settings ----------
function fillSettings() {
  const s = settings(), f = $('#setForm');
  $('#setVoice').innerHTML = VOICES.voices.map(v => `<option value="${v.id}">${esc(v.name)} — ${esc(v.description)}</option>`).join('');
  f.provider.value = s.provider; f.kokoroVoice.value = s.kokoroVoice || VOICES.default; f.elevenVoice.value = s.elevenVoice || ''; f.speed.value = s.speed;
}
$('#setForm').onsubmit = e => {
  e.preventDefault();
  const f = Object.fromEntries(new FormData(e.target));
  if (f.provider === 'elevenlabs' && !f.elevenVoice.trim()) return toast('Add an ElevenLabs Voice ID first');
  store.set('settings', { provider: f.provider, kokoroVoice: f.kokoroVoice, elevenVoice: f.elevenVoice.trim(), speed: f.speed });
  renderVoices(); voiceOptions($('#reqVoice')); $('#saved').textContent = 'Saved ✓'; setTimeout(() => $('#saved').textContent = '', 1500);
};

// ---------- start ----------
(async () => {
  [SITE, LIB, VOICES, BRAND] = await Promise.all(['content/site.json', 'content/library.json', 'content/voices.json', 'content/branding.json'].map(getJSON));
  $('#handle').textContent = SITE.handle;
  LIB.items.sort((a, b) => (a.day || 99) - (b.day || 99));
  await Promise.all(LIB.items.map(async i => { captions[i.slug] = await getText(i.caption); }));
  $('#ideas').innerHTML = '<span class="muted small" style="align-self:center">Ideas:</span>' + IDEAS.map(i => `<button type="button">${esc(i)}</button>`).join('');
  $('#ideas').onclick = e => { if (e.target.tagName === 'BUTTON') $('#reqForm').topic.value = e.target.textContent; };
  renderLibrary(); renderVoices(); renderBranding(); fillSettings(); voiceOptions($('#reqVoice'));
  const h = location.hash.slice(1); if (h) $(`#tabs [data-tab="${h}"]`)?.click();
})();
