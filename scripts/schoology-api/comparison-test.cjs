// Offline test; no network, school records, or real credentials.
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const calls = [], logs = [];
let serial = 0;
let mode = 'normal';
const base = 'https://api.schoology.com/v1/';
const roles = ['biology', 'anatomy', 'forensicsA2', 'forensicsA3'];
const window = { from: 1700000000, until: 1700100000 };
const config = { window, sections: {} };
roles.forEach((name, i) => {
  config.sections[name] = {
    sectionId: String(10 + i), assignmentId: String(20 + i), gradeItemId: String(30 + i),
    submissionSource: 'native_dropbox', baseline: {
      activeMemberCount: 1, submittedMemberCount: i === 1 ? 0 : 1,
      latestSubmittedAt: i === 1 ? null : 1700001000
    }
  };
});
config.sections.forensicsA2.submissionSource = 'drive';
const props = {
  SCHOOLOGY_KEY: 'test-key', SCHOOLOGY_SECRET: 'test-secret',
  get SCHOOLOGY_PILOT_SECTIONS() { return JSON.stringify(config); }
};
const res = (code, body, headers = {}) => ({
  getResponseCode: () => code, getContentText: () => JSON.stringify(body), getAllHeaders: () => headers
});
const ctx = {
  PropertiesService: { getScriptProperties: () => ({
    getProperties: () => ({ ...props }), getProperty: k => props[k]
  }) },
  Utilities: { getUuid: () => 'test-' + (++serial), sleep: () => {} },
  Logger: { log: msg => logs.push(msg) },
  UrlFetchApp: { fetch(url, opt) {
    calls.push({ url, opt });
    const endpoint = new URL(url);
    const match = /^\/v1\/sections\/(\d+)\/(enrollments|grade_items|submissions)(?:\/(\d+)\/)?$/.exec(endpoint.pathname);
    assert.ok(match, 'must remain in the four approved section collections');
    const [, sid, kind, gid] = match, idx = Number(sid) - 10;
    assert.ok(idx >= 0 && idx < 4);
    assert.ok(!endpoint.searchParams.has('with_attachments') || endpoint.searchParams.get('with_attachments') === '0');
    if (kind === 'enrollments') {
      if (mode === 'cross-redirect' && idx === 0) return res(303, {}, { Location: base + 'users/me' });
      if (mode === 'page-cap' && idx === 0) {
        const start = Number(endpoint.searchParams.get('start'));
        return res(200, { enrollment: [{ id: String(1000 + start), status: 1, admin: 1 }],
          links: { next: base + 'sections/10/enrollments?start=' + (start + 1) } });
      }
      if (mode === 'cycle' && idx === 0) return res(200, { enrollment: [], links: { next: url } });
      if (endpoint.searchParams.get('start') === '100') {
        return res(200, { enrollment: [{ id: '92', status: 1, admin: 0, name_display: 'PRIVATE_MARKER' }], total: 2 });
      }
      return res(200, { enrollment: [{ id: '91', status: 1, admin: 1 }], total: 2,
        links: { next: base + 'sections/' + sid + '/enrollments?start=100' } });
    }
    if (kind === 'grade_items') {
      // Two assignments claiming the configured grade item: the submissions read is keyed on
      // gradeItemId, so matching either one would count another assignment's work as this one's.
      if (mode === 'grade-item-collision' && idx === 0) return res(200, { assignment: [
        { type: 'assignment', id: 20, grade_item_id: 30, allow_dropbox: 1 },
        { type: 'assignment', id: 55, grade_item_id: 30, allow_dropbox: 1 }] });
      // Two rows claiming the configured assignment id, one with a different grade item.
      if (mode === 'assignment-collision' && idx === 0) return res(200, { assignment: [
        { type: 'assignment', id: 20, grade_item_id: 30, allow_dropbox: 1 },
        { type: 'assignment', id: 20, grade_item_id: 77, allow_dropbox: 1 }] });
      return res(200, { assignment: [
      // A manually added grade column carries grade_item_id 0; it is not the configured
      // item and must never fail the read (Katherine's Biology and Forensics A2 each have one).
      { type: 'grade_column', id: 86899401 + idx, grade_item_id: 0 },
      { type: 'assignment',
      id: 20 + idx, grade_item_id: 30 + idx + (mode === 'mapping' && idx === 0 ? 1 : 0), allow_dropbox: 1 }] });
    }
    assert.equal(gid, String(30 + idx));
    assert.equal(endpoint.searchParams.get('all_revisions'), '1');
    assert.notEqual(idx, 2, 'never assume Drive/LTI work is available through Dropbox');
    if (mode === 'same-path-redirect' && idx === 0) return res(303, {}, {
      Location: base + 'sections/10/submissions/30/?start=100&with_attachments=1'
    });
    if (mode === 'encoded-next' && idx === 0) return res(200, {
      revision: [], links: { next: base + 'sections/10/submissions/30/?start=100&%61ll_revisions=0' }
    });
    if (mode === 'duplicate-next' && idx === 0) return res(200, {
      revision: [], links: { next: base + 'sections/10/submissions/30/?start=100&start=101' }
    });
    if (mode === 'auth' && idx === 0) return res(401, { detail: 'PRIVATE_MARKER' });
    if (mode === 'ambiguous' && idx === 0) return res(200, { revision: [{ uid: '777777' }] });
    if (mode === 'malformed' && idx === 0) return res(200, { revisions: [] });
    if (mode === 'truncated' && idx === 0) return res(200, { revision: [], total: 2 });
    if (idx === 1) return res(200, { revision: [] });
    if (endpoint.searchParams.get('start') === '100') return res(200, { revision: [
      { uid: '777777', draft: '0', created: '1700001000' },
      { uid: '888888', draft: 0, created: window.until },
      { uid: '999999', draft: 0, created: window.from - 1 }
    ] });
    return res(200, { revision: [
      { uid: '777777', draft: 1, created: 1700002000 },
      { uid: '777777', draft: 0, created: 1700000100 },
      { uid: '777777', draft: 0, created: window.from, body: 'PRIVATE_MARKER' }
    ], links: { next: base + 'sections/' + sid + '/submissions/' + gid + '/?start=100&all_revisions=1&with_attachments=0' } });
  } }
};
vm.createContext(ctx);
const read = name => fs.readFileSync(__dirname + '/' + name, 'utf8');
vm.runInContext(read('SchoologyReadOnly.gs') + '\n' + read('SchoologyComparison.gs'), ctx);
const run = () => JSON.parse(JSON.stringify(ctx.testCompareFourSchoologySections()));
const correct = run();
assert.deepEqual(correct.sections.map(x => x.comparison.status), ['matched', 'matched', 'unverified', 'matched']);
assert.equal(correct.sections[0].enrollments.value, 1);
assert.equal(correct.sections[0].submissions.value.latestSubmittedAt, 1700001000);
assert.equal(correct.sections[0].submissions.value.submittedMemberCount, 1);
assert.equal(correct.sections[1].submissions.value.submittedMemberCount, 0);
assert.equal(correct.sections[1].submissions.value.latestSubmittedAt, null);
assert.equal(correct.sections[2].submissions.value, undefined);
config.sections.biology.baseline.activeMemberCount = 2;
assert.deepEqual(run().sections[0].comparison, { status: 'mismatch', differences: ['activeMemberCount'] });
delete config.sections.biology.baseline;
assert.equal(run().sections[0].comparison.status, 'baseline_required');
['auth', 'ambiguous', 'malformed', 'truncated', 'mapping', 'same-path-redirect', 'encoded-next', 'duplicate-next',
 'grade-item-collision', 'assignment-collision'].forEach(next => {
  mode = next;
  const before = calls.length;
  const b = run().sections[0];
  assert.equal(b.submissions.status, 'unverified');
  assert.equal(b.submissions.value, undefined);
  const reads = calls.slice(before).filter(c => c.url.includes('/10/submissions/'));
  if (next === 'mapping' || /collision/.test(next)) {
    // An ambiguous grade item must never be read, let alone compared.
    assert.equal(b.gradeItem.status, 'unverified', next);
    assert.equal(b.comparison.status, 'unverified', next);
    assert.equal(reads.length, 0, next);
  }
  if (/redirect|next/.test(next)) assert.equal(reads.length, 1);
});
['cross-redirect', 'cycle', 'page-cap'].forEach(next => {
  mode = next;
  const b = run().sections[0];
  assert.equal(b.enrollments.status, 'unverified');
  assert.equal(b.enrollments.value, undefined);
});
mode = 'normal';
config.sections.anatomy.sectionId = '10';
const before = calls.length;
assert.throws(run, /distinct/);
assert.equal(calls.length, before);
config.sections.anatomy.sectionId = '11';
config.window.until = config.window.from;
assert.throws(run, /Window/);
assert.equal(calls.length, before);
assert.ok(calls.every(c => c.opt.method === 'get' && c.opt.followRedirects === false));
assert.equal(new Set(calls.map(c => c.opt.headers.Authorization.match(/oauth_nonce="([^"]+)"/)[1])).size, calls.length);
assert.ok(logs.every(m => !/PRIVATE_MARKER|777777|888888|999999|test-secret/.test(m)));
console.log('Schoology comparison fixtures passed: exactly four sections; pages, draft, exact half-open window, mapping, non-Dropbox, missing evidence, privacy and redirect guards.');
