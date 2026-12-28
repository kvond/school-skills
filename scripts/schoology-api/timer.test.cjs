// Offline test for SchoologyTimer.gs with fake Apps Script services. No network, no real key, no real sheets.
const fs = require('fs'); const vm = require('vm'); const assert = require('assert');
const ro = fs.readFileSync(__dirname + '/SchoologyReadOnly.gs', 'utf8');
const gr = fs.readFileSync(__dirname + '/SchoologyGrades.gs', 'utf8');
const tm = fs.readFileSync(__dirname + '/SchoologyTimer.gs', 'utf8');

// A tiny sheet: rows of strings, 1-based get/set like Apps Script.
function sheet(rows) {
  const s = {
    rows,
    getLastRow: () => s.rows.length,
    getRange(r, c, nr = 1, nc = 1) {
      return {
        getDisplayValues: () => { const out = []; for (let i = 0; i < nr; i++) { const row = s.rows[r - 1 + i] || []; const o = []; for (let j = 0; j < nc; j++) o.push(row[c - 1 + j] === undefined ? '' : String(row[c - 1 + j])); out.push(o); } return out; },
        getDisplayValue: () => { const row = s.rows[r - 1] || []; return row[c - 1] === undefined ? '' : String(row[c - 1]); },
        getValue: () => { const row = s.rows[r - 1] || []; return row[c - 1] === undefined ? '' : row[c - 1]; },
        setValue: v => { while (s.rows.length < r) s.rows.push([]); s.rows[r - 1][c - 1] = v; },
        setValues: vs => { vs.forEach((row, i) => row.forEach((v, j) => { while (s.rows.length < r + i) s.rows.push([]); s.rows[r - 1 + i][c - 1 + j] = v; })); },
      };
    },
    appendRow: v => s.rows.push(v.slice()),
    insertRowBefore: r => { s.rows.splice(r - 1, 0, []); },
  };
  return s;
}

function world(opts = {}) {
  const calls = []; const props = { SCHOOLOGY_KEY: 'k', SCHOOLOGY_SECRET: 's' }; const logs = []; const triggers = [];
  const book = Object.assign({ '901': { grade: 6 }, '902': { grade: null }, '903': { grade: 100 } }, opts.book || {});
  const enroll = [
    { id: '901', uid: '11', school_uid: 'S1', admin: '0', status: '1' },
    { id: '902', uid: '12', school_uid: 'S2', admin: '0', status: '1' },
    { id: '903', uid: '13', school_uid: 'S3', admin: '0', status: '1' },
  ];
  const r = (code, body) => ({ getResponseCode: () => code, getContentText: () => JSON.stringify(body), getAllHeaders: () => ({}) });
  const csvTabs = {
    'A2 Forensics': sheet([
      ['email', 'unique_user_id', 'first_name', 'Lab A'],
      ['', 'S1', 'x', 8.7],
      ['', 'S2', 'x', ''],
      ['', 'S3', 'x', '90'],
      ['', 'S2', 'x', 8.66],
      ['', 'S1', 'x', 'six'],
      ['', 'S1', 'x', 9],
    ]),
  };
  const ready = sheet([['Batch ID', 'Created', 'Course', 'Assignment', 'Row count', 'CSV Upload rows', 'Status', 'Checked by']].concat(opts.batches || []));
  const runs = sheet([['h']]); const posted = sheet([['h']]);
  const audit = sheet([['h'], ['t', 'Notes score', 'A2 Forensics', '', 'n', 'S1', 'Lab A', '10', '', '', '6', 'Ready (batch B1)']]);
  const lastRun = sheet([['Date', 'IC handoff', 'Printables', 'Printed out']].concat(opts.lastRun || [['2026-12-20', 'older', '', '✓']]));
  const checklist = { 'Ready batches': ready, 'Runs': runs, 'Posted log': posted, 'Submission audit': audit, 'Last run date': lastRun };
  const ctx = {
    PropertiesService: { getScriptProperties: () => ({ getProperties: () => Object.assign({}, props), getProperty: n => (n in props ? props[n] : null), setProperty: (n, v) => { props[n] = v; } }) },
    Utilities: { getUuid: () => 'u', sleep: () => {}, formatDate: () => '2026-12-21 9:00 AM' },
    Logger: { log: m => logs.push(String(m)) },
    LockService: { getScriptLock: () => ({ tryLock: () => opts.locked !== true, releaseLock: () => {} }) },
    SpreadsheetApp: {
      openById: id => ({ getSheetByName: n => (id === '1Vi-WHFI6pOWZQPg9ZfBiZQAUm4PwJpn5R4htgoAhOfs' ? csvTabs[n] : checklist[n]) || null }),
      flush: () => {},
    },
    ScriptApp: {
      getProjectTriggers: () => triggers.slice(),
      deleteTrigger: t => triggers.splice(triggers.indexOf(t), 1),
      WeekDay: { MONDAY: 'MON', TUESDAY: 'TUE', WEDNESDAY: 'WED', THURSDAY: 'THU', FRIDAY: 'FRI', SATURDAY: 'SAT', SUNDAY: 'SUN' },
      newTrigger: h => ({ timeBased: () => ({ onWeekDay: d => ({ atHour: n => { const mk = m => () => { const t = { getHandlerFunction: () => h, getEventType: () => 'CLOCK', day: d, hour: n, minute: m }; triggers.push(t); return t; }; return { create: mk(undefined), nearMinute: m => ({ create: mk(m) }) }; } }) }) }),
    },
    UrlFetchApp: { fetch(url, opt) {
      calls.push({ url, opt });
      if (opt.method === 'put') {
        assert.ok(/\/v1\/sections\/8509076519\/grades$/.test(url));
        const items = JSON.parse(opt.payload).grades.grade.map(g => { book[String(g.enrollment_id)] = { grade: g.grade }; return { response_code: 204 }; });
        return r(207, { grades: { grade: items } });
      }
      if (url.includes('/assignments')) return r(200, { assignment: [{ id: '500', title: 'Lab A', max_points: '100' }], links: {} });
      if (url.includes('/enrollments')) return r(200, { enrollment: enroll, links: {} });
      if (url.includes('/grades?assignment_id=500')) return r(200, { grades: { grade: Object.keys(book).map(e => Object.assign({ assignment_id: 500, enrollment_id: Number(e) }, book[e])) } });
      return r(404, {});
    } },
    Date, Math, JSON, encodeURIComponent, Array, String, Number, Object, Error, isFinite,
  };
  vm.createContext(ctx); vm.runInContext(ro, ctx); vm.runInContext(gr, ctx); vm.runInContext(tm, ctx);
  return { ctx, calls, book, logs, props, ready, runs, posted, audit, triggers, lastRun };
}
const puts = w => w.calls.filter(c => c.opt.method === 'put').length;

// Parser: accepted and refused cell lists.
let w = world();
const P = x => JSON.parse(JSON.stringify(w.ctx.loop2ParseCells_(x)));
assert.deepStrictEqual(P("A2 Forensics'!Z2"), { tab: 'A2 Forensics', sectionId: '8509076519', column: 'Z', rows: [2] });
assert.deepStrictEqual(P("'A3 Forensics'!AE5, AE7, AE8").rows, [5, 7, 8]);
assert.deepStrictEqual(P("A2 Forensics'!Z2:Z4 (row 3 blank: student not in Schoology)").rows, [2, 3, 4]);
assert.deepStrictEqual(P('B3 A&P!O2:O5').tab, 'B3 A&P');
assert.ok(P('A2 Forensics U2:U4').error, 'no ! is refused');
assert.ok(P("A3 Forensics'!AC (rows 5, 7)").error, 'prose row list is refused');
assert.ok(P("B3 A&P!P2 and P5 only").error, 'prose is refused');
assert.ok(P("A2 Forensics'!Z2, AA3").error, 'two columns refused');
assert.ok(P("Other tab'!Z2").error, 'unknown tab refused');
assert.ok(P("A2 Forensics'!Z1").error, 'header row refused');

// Nothing Ready: nothing written, nothing sent.
w = world({ batches: [['B0', '', 'A2 Forensics', 'Lab A', '1', "A2 Forensics'!D2", 'Posted 2026-12-19']] });
assert.deepStrictEqual(JSON.parse(JSON.stringify(w.ctx.loop2PostReadyBatches())), { ready: 0 });
assert.strictEqual(w.runs.rows.length, 1); assert.strictEqual(puts(w), 0);
assert.ok(/^9:00 AM Schoology API timer: nothing Ready to post/.test(w.lastRun.rows[1][1]), 'a run with nothing Ready still shows on Last run date');
assert.ok(!/Runs, timer row/.test(w.lastRun.rows[1][1]), 'a run that wrote no Runs row names none: ' + w.lastRun.rows[1][1]);

// Dry run: writes nothing anywhere.
const B1 = ['B1', '', 'A2 Forensics', 'Lab A', '2', "A2 Forensics'!D2:D4 (row 3 blank)", 'Ready'];
w = world({ batches: [B1] });
w.ctx.loop2DryRun();
assert.strictEqual(puts(w), 0); assert.strictEqual(w.runs.rows.length, 1); assert.strictEqual(w.ready.rows[1][6], 'Ready');
assert.ok(w.logs.some(l => /would post 1, higher in Schoology 1/.test(l)), w.logs.join('\n'));

// Apply: claims Runs first, posts, keeps the higher score, logs everything.
w = world({ batches: [B1] });
let out = w.ctx.loop2PostReadyBatches();
assert.strictEqual(puts(w), 1);
assert.strictEqual(w.book['901'].grade, 8.7, 'raised 6 to 8.7');
assert.strictEqual(w.book['903'].grade, 100, 'higher score kept');
assert.strictEqual(w.ready.rows[1][6], 'Posted 2026-12-21 9:00 AM (timer)');
assert.strictEqual(w.posted.rows.length, 2); assert.strictEqual(w.posted.rows[1][3], '1');
assert.ok(/1 higher in Schoology/.test(w.posted.rows[1][4]));
assert.strictEqual(w.audit.rows[1][11], 'Posted (batch B1, 2026-12-21 9:00 AM, timer)');
assert.strictEqual(w.runs.rows.length, 2); assert.strictEqual(w.runs.rows[1][8], 'done');
assert.ok(!/S1|S3/.test(w.runs.rows[1].join(' ') + w.posted.rows[1].join(' ')), 'no student IDs in Runs or Posted log');
// No row for today: a new one goes on top (row 2), older rows stay below; the Runs row says so.
assert.strictEqual(w.lastRun.rows[1][0], "'2026-12-21");
assert.ok(/^9:00 AM Schoology API timer: B1 1 posted, 1 higher kept, read back/.test(w.lastRun.rows[1][1]), w.lastRun.rows[1][1]);
assert.ok(/\(Runs, timer row\)\.$/.test(w.lastRun.rows[1][1]), 'a run that wrote a Runs row names it: ' + w.lastRun.rows[1][1]);
assert.strictEqual(w.lastRun.rows[2][0], '2026-12-20'); assert.strictEqual(w.lastRun.rows.length, 3);
assert.ok(/Last run date row updated and read back/.test(w.runs.rows[1][2]), w.runs.rows[1][2]);
assert.ok(!/S1|S3/.test(w.lastRun.rows[1].join(' ')), 'no student IDs in Last run date');
// Second run: the batch is no longer Ready, nothing is sent again.
w.ctx.loop2PostReadyBatches();
assert.strictEqual(puts(w), 1); assert.strictEqual(w.runs.rows.length, 2);

// A row for today already: the timer extends it, adds no row.
w = world({ batches: [B1.slice(0, 6).concat('Ready')], lastRun: [['2026-12-21', '6:45 AM cloud run: 1 batch Ready', '', '']] });
w.ctx.loop2PostReadyBatches();
assert.strictEqual(w.lastRun.rows.length, 2);
assert.ok(/^6:45 AM cloud run: 1 batch Ready \| 9:00 AM Schoology API timer: B1 1 posted/.test(w.lastRun.rows[1][1]), w.lastRun.rows[1][1]);
// Nothing postable (only skips): the run still shows on Last run date.
w = world({ batches: [['B2', '', 'A2 Forensics', 'Lab A', '3', "A2 Forensics'!D2:D4", 'Ready']] });
w.ctx.loop2PostReadyBatches();
assert.ok(/nothing posted; 1 not posted/.test(w.lastRun.rows[1][1]), w.lastRun.rows[1][1]);
// Dry run never writes Last run date.
w = world({ batches: [] }); w.ctx.loop2DryRun(); assert.strictEqual(w.lastRun.rows[1][1], 'older');

// Row count mismatch or header mismatch: stays Ready, reported once, never sent.
w = world({ batches: [['B2', '', 'A2 Forensics', 'Lab A', '3', "A2 Forensics'!D2:D4", 'Ready'], ['B3', '', 'A2 Forensics', 'Lab B', '1', "A2 Forensics'!D2", 'Ready']] });
w.ctx.loop2PostReadyBatches();
assert.strictEqual(puts(w), 0);
assert.strictEqual(w.ready.rows[1][6], 'Ready'); assert.strictEqual(w.ready.rows[2][6], 'Ready');
assert.ok(/B2 stays Ready/.test(w.runs.rows[1][3]) && /B3 stays Ready/.test(w.runs.rows[1][3]));
w.ctx.loop2PostReadyBatches();
assert.strictEqual(w.runs.rows.length, 2, 'the same skip is not reported again');

// Noted CSV header is accepted.
w = world({ batches: [['B4', '', 'A2 Forensics', 'Lab A (Revision)', '1', "A2 Forensics'!D2 (CSV header: Lab A)", 'Ready']] });
// Schoology title differs from the header: the assignment lookup fails, so the batch stops and is never resent.
w.ctx.loop2PostReadyBatches();
assert.strictEqual(puts(w), 0);
assert.ok(/^Not posted or uncertain/.test(w.ready.rows[1][6]), w.ready.rows[1][6]);

// Raw values: an unrounded score posts nothing, text is refused, a student named twice is refused.
w = world({ batches: [['B5', '', 'A2 Forensics', 'Lab A', '1', "A2 Forensics'!D5", 'Ready']] });
w.ctx.loop2PostReadyBatches();
assert.strictEqual(puts(w), 0); assert.ok(/^Not posted: held: score not rounded/.test(w.ready.rows[1][6]), w.ready.rows[1][6]);
w = world({ batches: [['B6', '', 'A2 Forensics', 'Lab A', '1', "A2 Forensics'!D6", 'Ready'], ['B7', '', 'A2 Forensics', 'Lab A', '2', "A2 Forensics'!D2, D6", 'Ready']] });
w.ctx.loop2PostReadyBatches();
assert.strictEqual(puts(w), 0); assert.strictEqual(w.ready.rows[1][6], 'Ready'); assert.strictEqual(w.ready.rows[2][6], 'Ready');
assert.ok(/plain number/.test(w.runs.rows[1][3]));
w = world({ batches: [['B8', '', 'A2 Forensics', 'Lab A', '2', "A2 Forensics'!D2, D7", 'Ready']] });
w.ctx.loop2PostReadyBatches();
assert.ok(/named twice/.test(w.runs.rows[1][3]));
// The skip list keeps only batches still Ready.
assert.deepStrictEqual(Object.keys(JSON.parse(w.props.LOOP2_TIMER_REPORTED)), ['B8']);

// Another run holds the lock: this one does nothing.
w = world({ batches: [B1], locked: true });
assert.strictEqual(w.ctx.loop2PostReadyBatches(), null); assert.strictEqual(puts(w), 0);

// Timer install replaces, never duplicates; remove clears only its own.
w = world();
w.ctx.loop2InstallTimer(); w.ctx.loop2InstallTimer();
assert.strictEqual(w.triggers.length, 10, 'two triggers per weekday, reinstall replaces');
assert.deepStrictEqual(w.triggers.map(t => t.day), ['MON', 'MON', 'TUE', 'TUE', 'WED', 'WED', 'THU', 'THU', 'FRI', 'FRI']);
assert.ok(w.triggers.every(t => t.getHandlerFunction() === 'loop2PostReadyBatches'));
assert.strictEqual(w.triggers.filter(t => t.hour === 7 && t.minute === undefined).length, 5, '7 AM hour each weekday');
assert.strictEqual(w.triggers.filter(t => t.hour === 15 && t.minute === 15).length, 5, '3 PM backup each weekday');
w.ctx.loop2RemoveTimer(); assert.strictEqual(w.triggers.length, 0);

console.log('timer tests ok');
