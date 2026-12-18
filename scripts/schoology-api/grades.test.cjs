// Offline test for SchoologyGrades.gs with fake Apps Script services. No network, no real key.
const fs = require('fs'); const vm = require('vm'); const assert = require('assert');
const ro = fs.readFileSync(__dirname + '/SchoologyReadOnly.gs', 'utf8');
const gr = fs.readFileSync(__dirname + '/SchoologyGrades.gs', 'utf8');

function world(opts = {}) {
  const calls = []; const props = { SCHOOLOGY_KEY: 'k', SCHOOLOGY_SECRET: 's' };
  // Gradebook state: enrollment id -> grade
  const book = Object.assign({ '901': { grade: 50 }, '902': { grade: null }, '903': { grade: 0 }, '904': { grade: null, exception: 1 } }, opts.book || {});
  const enroll = [
    { id: '900', uid: '1', school_uid: 'T1', admin: '1', status: '1' },
    { id: '901', uid: '11', school_uid: 'S1', admin: '0', status: '1' },
    { id: '902', uid: '12', school_uid: 'S2', admin: '0', status: '1' },
    { id: '903', uid: '13', school_uid: 'S3', admin: '0', status: '1' },
    { id: '904', uid: '14', school_uid: 'S4', admin: '0', status: '1' },
    { id: '905', uid: '15', school_uid: 'LEFT', admin: '0', status: '5' },
  ];
  let uuid = 0; const logs = [];
  const r = (code, body) => ({ getResponseCode: () => code, getContentText: () => JSON.stringify(body), getAllHeaders: () => ({}) });
  const ctx = {
    PropertiesService: { getScriptProperties: () => ({ getProperties: () => Object.assign({}, props), getProperty: n => props[n] || null }) },
    Utilities: { getUuid: () => 'u' + (++uuid), sleep: () => {} },
    Logger: { log: m => logs.push(String(m)) },
    UrlFetchApp: { fetch(url, opt) {
      calls.push({ url, opt });
      if (opt.method === 'put') {
        assert.ok(/\/v1\/sections\/77\/grades$/.test(url));
        // Live Schoology answers 207 with one response_code per grade (seen Dec 18, 2026).
        const items = JSON.parse(opt.payload).grades.grade.map(g => {
          if (String(g.enrollment_id) === opts.failEnrollment) return { response_code: 400 };
          book[String(g.enrollment_id)] = { grade: g.grade }; return { response_code: 204 };
        });
        if (opts.putStatus) return r(opts.putStatus, opts.putBody || {});
        return r(207, { grades: { grade: items }, final_comments: { final_comment: [] }, override_grades: { section_override_grade: [] } });
      }
      if (url.includes('/sections/77/assignments')) return r(200, { assignment: [{ id: '500', title: 'Lab A', max_points: '100' }, { id: '501', title: 'Dup', max_points: '10' }, { id: '502', title: 'Dup', max_points: '10' }], links: {} });
      if (url.includes('/sections/77/enrollments')) return r(200, { enrollment: enroll, links: {} });
      if (url.includes('/sections/77/grades?assignment_id=500')) {
        let rows = Object.keys(book).map(e => Object.assign({ assignment_id: 500, enrollment_id: Number(e) }, book[e]));
        const one = url.match(/&enrollment_id=(\d+)/);
        if (one) return r(200, { grades: { grade: rows.filter(x => String(x.enrollment_id) === one[1]) } });
        // opts.pageSize: answer in pages with links.next, like a long section would.
        if (opts.pageSize) {
          const start = Number((url.match(/start=(\d+)/) || [0, 0])[1]);
          const next = start + opts.pageSize < rows.length ? 'https://api.schoology.com/v1/sections/77/grades?assignment_id=500&start=' + (start + opts.pageSize) + '&limit=' + opts.pageSize : null;
          rows = rows.slice(start, start + opts.pageSize);
          if (opts.dropNext) return r(200, { grades: { grade: rows } });
          return r(200, { grades: { grade: rows }, links: next ? { next } : {} });
        }
        return r(200, { grades: { grade: rows } });
      }
      if (url.includes('/sections/77/submissions/500')) return r(200, { revision: [{ uid: '11', created: 1766000000, late: 0, draft: 0, num_items: 1 }, { uid: '99', created: 1 }], links: {} });
      return r(404, {});
    } },
    Date, Math, JSON, encodeURIComponent, Array, String, Number, Object, Error, isFinite,
  };
  vm.createContext(ctx); vm.runInContext(ro, ctx); vm.runInContext(gr, ctx);
  return { ctx, calls, book, logs, props };
}

// Dry run writes nothing and classifies every row.
let w = world();
let out = w.ctx.schoologyPostScores_('77', 'Lab A', [
  { school_uid: 'S1', score: 92.3 },   // raises 50 -> would post
  { school_uid: 'S2', score: 0 },      // blank -> zero would post
  { school_uid: 'S3', score: 40.55 },  // not rounded
  { school_uid: 'S4', score: 80 },     // excused
  { school_uid: 'LEFT', score: 70 },   // left the class
  { school_uid: 'S1', score: 99 },     // listed twice
  { school_uid: 'S3', score: 120 },    // over points (second S3 is a dup though)
]);
const o = out.results.map(x => x.outcome);
assert.deepStrictEqual(JSON.parse(JSON.stringify(o)), [
  'would post (dry run)', 'would post (dry run)', 'held: score not rounded to the nearest tenth',
  'skipped: cell marked excused, incomplete or missing in Schoology (exception 1)', 'held: 0 active students match this ID', 'held: student listed twice', 'held: student listed twice']);
assert.ok(w.calls.every(c => c.opt.method === 'get'), 'dry run sends no write');

// Apply: posts, never lowers, reads back.
w = world();
out = w.ctx.schoologyPostScores_('77', 'Lab A', [{ school_uid: 'S1', score: 92.3 }, { school_uid: 'S3', score: 0 }, { school_uid: 'S2', score: 100 }], { apply: true });
assert.deepStrictEqual(JSON.parse(JSON.stringify(out.results.map(x => x.outcome))), ['posted, read back 92.3', 'skipped: Schoology already holds 0', 'posted, read back 100']);
const puts = w.calls.filter(c => c.opt.method === 'put');
assert.strictEqual(puts.length, 1);
assert.deepStrictEqual(JSON.parse(puts[0].opt.payload), { grades: { grade: [
  { type: 'assignment', assignment_id: 500, enrollment_id: 901, grade: 92.3 },
  { type: 'assignment', assignment_id: 500, enrollment_id: 902, grade: 100 }] } });
assert.ok(puts[0].opt.followRedirects === false);
assert.strictEqual(w.book['903'].grade, 0, 'existing 0 not touched by an equal 0');

// A grade Schoology refuses inside the 207 is reported, not counted as posted.
w = world({ failEnrollment: '902' });
out = w.ctx.schoologyPostScores_('77', 'Lab A', [{ school_uid: 'S1', score: 92.3 }, { school_uid: 'S2', score: 100 }], { apply: true });
assert.deepStrictEqual(JSON.parse(JSON.stringify(out.results.map(x => x.outcome))), ['posted, read back 92.3', 'NOT CONFIRMED: Schoology answered 400, read back null']);

// A plain 204 still works; a 400 or a 207 without one result per grade throws.
w = world({ putStatus: 204 });
out = w.ctx.schoologyPostScores_('77', 'Lab A', [{ school_uid: 'S2', score: 100 }], { apply: true });
assert.strictEqual(out.results[0].outcome, 'posted, read back 100');
w = world({ putStatus: 400 });
assert.throws(() => w.ctx.schoologyPostScores_('77', 'Lab A', [{ school_uid: 'S2', score: 100 }], { apply: true }), /answered 400/);
w = world({ putStatus: 207, putBody: { grades: { grade: [] } } });
assert.throws(() => w.ctx.schoologyPostScores_('77', 'Lab A', [{ school_uid: 'S2', score: 100 }], { apply: true }), /without one result per grade/);

// Over points, a non-number cell and a missing-flagged cell are never written.
w = world({ book: { '903': { grade: 'A' }, '902': { grade: null, exception: 3 } } });
out = w.ctx.schoologyPostScores_('77', 'Lab A', [{ school_uid: 'S1', score: 120 }, { school_uid: 'S3', score: 90 }, { school_uid: 'S2', score: 80 }], { apply: true });
assert.deepStrictEqual(JSON.parse(JSON.stringify(out.results.map(x => x.outcome))), ['held: score outside 0 to 100', 'held: Schoology cell holds something that is not a number', 'skipped: cell marked excused, incomplete or missing in Schoology (exception 3)']);
assert.ok(!w.calls.some(c => c.opt.method === 'put'));

// Grades come in pages: a higher score on a later page is still seen and kept.
w = world({ pageSize: 2, book: { '904': { grade: 95 } } });
out = w.ctx.schoologyPostScores_('77', 'Lab A', [{ school_uid: 'S4', score: 80 }], { apply: true });
assert.strictEqual(out.results[0].outcome, 'skipped: Schoology already holds 95');
assert.ok(!w.calls.some(c => /&enrollment_id=/.test(c.url)), 'found through paging, not the one-student read');
// Even if Schoology cuts the list off with no next link, the student is read on their own.
w = world({ pageSize: 2, dropNext: true, book: { '904': { grade: 95 } } });
out = w.ctx.schoologyPostScores_('77', 'Lab A', [{ school_uid: 'S4', score: 80 }], { apply: true });
assert.strictEqual(out.results[0].outcome, 'skipped: Schoology already holds 95');
assert.ok(w.calls.some(c => /&enrollment_id=904$/.test(c.url)));
assert.ok(!w.calls.some(c => c.opt.method === 'put'));

// Lower score never sent.
w = world();
out = w.ctx.schoologyPostScores_('77', 'Lab A', [{ school_uid: 'S1', score: 40 }], { apply: true });
assert.strictEqual(out.results[0].outcome, 'skipped: Schoology already holds 50');
assert.ok(!w.calls.some(c => c.opt.method === 'put'));

// Ambiguous assignment title, bad ids, foreign fields, other paths are refused.
assert.throws(() => w.ctx.schoologyPostScores_('77', 'Dup', [{ school_uid: 'S1', score: 1 }]), /2 assignments match/);
assert.throws(() => w.ctx.schoologyPostScores_('77/../users', 'Lab A', [{ school_uid: 'S1', score: 1 }]), /Not a Schoology id/);
assert.throws(() => w.ctx.schoologyPutGrades_('77', [{ type: 'assignment', assignment_id: 1, enrollment_id: 1, grade: 1, comment: 'x' }]), /Refusing a grade entry/);
assert.throws(() => w.ctx.schoologyPutGrades_('77', [{ type: 'assignment', assignment_id: 1, enrollment_id: 1, grade: 1, exception: 1 }]), /Refusing a grade entry/);

// Turn-ins: only active students, mapped to Unique User ID.
w = world();
const t = w.ctx.schoologyTurnIns_('77', 'Lab A');
assert.deepStrictEqual(JSON.parse(JSON.stringify(t.map(x => x.school_uid))), ['S1']);

// The only write method in either file is the one PUT to a section gradebook; nothing deletes or messages.
const code = (ro + gr).replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/.*$/gm, '');
assert.strictEqual((code.match(/method:\s*'put'/g) || []).length, 1);
assert.ok(!/method:\s*'(post|delete|patch)'/i.test(code));
assert.ok(!/messages|\/comments|delete/i.test(code), 'no message, comment or delete calls');
assert.ok(!w.logs.join('\n').includes('"s"'), 'secret never logged');
console.log('ok grades');
