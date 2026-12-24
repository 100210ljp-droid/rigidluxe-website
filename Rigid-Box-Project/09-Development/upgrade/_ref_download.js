const { chromium } = require('playwright');
const fs = require('fs');
const https = require('https');
(async () => {
  const d = require('./_ref_images.json');
  let names = [...new Set(d.images.filter(i => i.src.startsWith('http')).map(i => i.src))];
  // strip WP -WxH size suffixes to get originals
  names = names.map(u => u.replace(/-\d+x\d+(\.\w+)$/, '$1'));
  names = [...new Set(names)];
  console.log('download list', names.length);
  const ok = [], fail = [];
  for (const u of names) {
    const base = decodeURIComponent(u.split('/').pop());
    const name = base.replace(/[^A-Za-z0-9._-]/g, '_').toLowerCase();
    const out = 'upgrade/_ref_dl/' + name;
    if (fs.existsSync(out) && fs.statSync(out).size > 1000) { ok.push(name); continue; }
    try {
      const res = await fetch(u, { headers: { 'User-Agent': 'Mozilla/5.0' } });
      if (!res.ok) { fail.push([u, res.status]); continue; }
      const buf = Buffer.from(await res.arrayBuffer());
      if (buf.length < 1000) { fail.push([u, 'small']); continue; }
      fs.writeFileSync(out, buf);
      ok.push(name);
    } catch (e) { fail.push([u, e.message.slice(0,60)]); }
  }
  console.log('ok', ok.length, 'fail', fail.length);
  if (fail.length) console.log(fail.slice(0,10));
  fs.writeFileSync('upgrade/_ref_dl_list.json', JSON.stringify({ ok, fail }, null, 1));
})();
