const http = require('http');
const fs = require('fs');
const { URL } = require('url');
const base = 'http://127.0.0.1:8765/';
const files = fs.readdirSync('site/assets/images/ref').filter(f => f.endsWith('.webp'));
(async () => {
  let ok = 0, fail = [];
  for (const f of files) {
    const code = await new Promise((res) => {
      http.get(new URL('assets/images/ref/' + f, base), r => res(r.statusCode)).on('error', () => res(0));
    });
    if (code === 200) ok++; else fail.push([f, code]);
  }
  console.log('ref images:', files.length, 'OK:', ok, 'FAIL:', fail.slice(0, 10));
})();
