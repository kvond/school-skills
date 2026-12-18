// Offline test with fake Apps Script services. No network, no real key.
const fs = require('fs'); const vm = require('vm'); const assert = require('assert');
const src = fs.readFileSync(__dirname + '/SchoologyReadOnly.gs', 'utf8');
const calls = []; const props = { Schoology_Key: 'fake-key', ' schoology_secret ': 'fake&secret' };
let uuid = 0;
const ctx = {
  PropertiesService: { getScriptProperties: () => ({ getProperties: () => Object.assign({}, props) }) },
  Utilities: { getUuid: () => 'uuid-' + (++uuid), sleep: () => {} },
  Logger: { log: m => { ctx.logs.push(String(m)); } }, logs: [],
  UrlFetchApp: { fetch(url, opt) {
    calls.push({ url, opt });
    const r = (code, body, headers = {}) => ({ getResponseCode: () => code, getContentText: () => JSON.stringify(body), getAllHeaders: () => headers });
    if (url.endsWith('/v1/users/me')) return r(303, {}, { Location: 'https://api.schoology.com/v1/users/42' });
    if (url.endsWith('/v1/users/42')) return r(200, { uid: '42', name_display: 'X' });
    if (url.includes('/users/42/sections?start=0')) return r(200, { section: [{ id: '1', course_title: 'Biology', section_title: 'A1' }], links: { next: 'https://api.schoology.com/v1/users/42/sections?start=100&limit=100' } });
    if (url.includes('start=100')) return r(200, { section: [{ id: '2', course_title: 'Forensics', section_title: 'A2' }], links: {} });
    return r(404, {});
  } },
  Date, Math, JSON, encodeURIComponent, Array, String, Error,
};
vm.createContext(ctx); vm.runInContext(src, ctx);
const out = ctx.testListMySections();
assert.strictEqual(JSON.stringify(out.map(s => s.id)), '["1","2"]');
assert.ok(calls.every(c => c.opt.method === 'get' && c.opt.followRedirects === false));
const auths = calls.map(c => c.opt.headers.Authorization);
assert.strictEqual(new Set(auths.map(a => a.match(/oauth_nonce="([^"]+)"/)[1])).size, auths.length, 'fresh nonce each request');
assert.ok(auths[0].startsWith('OAuth realm="Schoology API",oauth_consumer_key="fake-key",oauth_token="",'));
assert.ok(auths[0].endsWith('oauth_signature="fake%26secret%26"'));
assert.ok(!ctx.logs.join('\n').includes('secret'), 'secret never logged');
assert.throws(() => ctx.schoologyUrl_('https://evil.example.com/v1/x'));
assert.ok(!/\b(post|put|delete|patch)\b/i.test(src.replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/.*$/gm, '')), 'no write methods in code');
console.log('ok', calls.length, 'calls;', ctx.logs.join(' | '));
