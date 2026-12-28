/**
 * Timed posting of Ready batches to Schoology.
 * Katherine, 2026-12-21, to "should I add a timer so Ready scores post to Schoology while your
 * computer is closed?": "add the timer".
 *
 * Time-driven triggers run loop2PostReadyBatches once each weekday in the 7 AM hour, after the 6:30
 * grading run, on Google's servers, as Katherine (her Red Clay account, which owns the Grading
 * Checklist and the Schoology CSV Upload), so no computer or Chrome needs to be open. The 2:15 PM
 * closure is browser-only and never posts grades. It was hourly from 2026-12-21 9 AM; Katherine,
 * 2026-12-21: "its not needed if it runs at 2:15 and 6:30 or 7 am".
 * A second weekday run after the 2:15 PM closure is a backup, so eligible scores and zeros Duet
 * staged still post if the browser closure is stopped (Katherine, 2026-12-22, to "Add the 2:20 backup?":
 * "Add it"). It moved from about 2:20 to about 3:00 to 3:30 PM so that it runs after the closure stages
 * that day's zeros (Katherine, 2026-12-28: "keep same day zeros"). Apps Script picks its minute:
 * atHour(15) with nearMinute(15) runs it between about 3:00 and
 * 3:30 PM, never before 3:00. A batch either timer invocation has claimed is no longer Ready, so a second
 * invocation leaves it alone.
 *
 * Needs SchoologyReadOnly.gs and SchoologyGrades.gs in the same project.
 *
 * What one run does:
 *   1. Reads the last rows of the Grading Checklist's Ready batches tab. Only a row whose Status is
 *      exactly "Ready" is a candidate. Nothing Ready: it adds "nothing Ready to post" to today's
 *      Last run date row and stops, so every run shows there (Katherine, 2026-12-22: "can we get
 *      some proof now?").
 *   2. Reads each candidate's cells from the CSV Upload, and posts only when it can read them
 *      exactly: a known class tab, one column, the column's header equal to the batch's Assignment
 *      (or named after "CSV header:" in the row's note), and as many scores as the batch's Row count.
 *      Anything else stays "Ready" for Duet to reconcile; the Runs row says why (once per batch).
 *   3. Writes a Runs row (claim, state open) before any other write, then sets the batch's Status
 *      to "Posting (timer ...)" so no other run sends it, and posts it with schoologyPostScores_:
 *      never lowers a score, never touches an excused cell, reads every posted cell back.
 *   4. Writes the Posted log row, the batch Status, the Submission audit rows for scores that
 *      read back, writes or extends today's Last run date row, and finishes the Runs row.
 *      Every Loop 2 run writes or extends that day's Last run date row, at the top (row 2), newest
 *      day first (Katherine, 2026-12-22, main chat: "grading checklist doesn't show a 12-222 run";
 *      "its not the runs tab I check its the last run date tab and latest runs go at the TOP").
 * A batch that fails or is not confirmed is never sent again by the timer: its Status is no longer
 * "Ready", and the Runs row says to read the gradebook before any retry.
 * It never computes, changes or estimates a score, and never writes anything but grades.
 */

var LOOP2_TIMER_ = {
  checklistId: '1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI',
  csvId: '1Vi-WHFI6pOWZQPg9ZfBiZQAUm4PwJpn5R4htgoAhOfs',
  tz: 'America/New_York',
  // CSV Upload tab (as the Ready batches row names it) -> Schoology section id
  // (read with testListMySections, 2026-12-19).
  sections: {
    'A2 Forensics': '8509076519',
    'A3 Forensics': '8509076521',
    'Biology IDS': '8509076266',
    'B3 A&P': '8509076512'
  },
  handler: 'loop2PostReadyBatches',
  // Two weekly triggers per school weekday: the 7 AM hour (Apps Script picks the minute), and the
  // backup after the closure at hour 15 (nearMinute 15 = about 3:00 to 3:30 PM).
  weekdays: ['MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY'],
  times: [{ hour: 7 }, { hour: 15, nearMinute: 15 }],
  scanRows: 80,
  auditRows: 300,
  executor: 'Apps Script timer (Schoology API), her Red Clay account',
  budgetMs: 4 * 60 * 1000 // stop claiming new batches after 4 minutes (Apps Script stops a run at 6)
};

/** The trigger's function. Posts every Ready batch it can read exactly. */
function loop2PostReadyBatches() {
  var lock = LockService.getScriptLock();
  if (!lock.tryLock(1000)) { Logger.log('Another timer run is still going; this one stops.'); return null; }
  try {
    return loop2Run_({ apply: true });
  } finally {
    lock.releaseLock();
  }
}

/** Run by hand: shows what the timer would post. Writes nothing to Schoology or to any sheet. */
function loop2DryRun() {
  return loop2Run_({ apply: false });
}

/** Run by hand once: installs the weekday 7 AM and 3 PM timers (replacing any earlier copy, hourly included). */
function loop2InstallTimer() {
  loop2RemoveTimer();
  LOOP2_TIMER_.weekdays.forEach(function (day) {
    LOOP2_TIMER_.times.forEach(function (t) {
      var b = ScriptApp.newTrigger(LOOP2_TIMER_.handler).timeBased()
        .onWeekDay(ScriptApp.WeekDay[day]).atHour(t.hour);
      if (t.nearMinute !== undefined) b = b.nearMinute(t.nearMinute);
      b.create();
    });
  });
  return loop2TimerStatus();
}

/** Run by hand to stop the timer. Removes only this file's trigger. */
function loop2RemoveTimer() {
  var n = 0;
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === LOOP2_TIMER_.handler) { ScriptApp.deleteTrigger(t); n++; }
  });
  Logger.log('Removed ' + n + ' timer trigger(s).');
  return n;
}

/** Lists the project's triggers and the last timer run. */
function loop2TimerStatus() {
  var list = ScriptApp.getProjectTriggers().map(function (t) {
    return t.getHandlerFunction() + ' (' + t.getEventType() + ')';
  });
  var last = PropertiesService.getScriptProperties().getProperty('LOOP2_TIMER_LAST') || 'never';
  Logger.log('Triggers: ' + (list.length ? list.join(', ') : 'none') + '. Last timer run: ' + last);
  return { triggers: list, last: last };
}

function loop2Now_() {
  return Utilities.formatDate(new Date(), LOOP2_TIMER_.tz, 'yyyy-MM-dd h:mm a');
}

/**
 * Reads one Ready batches row's cell list exactly. Returns {tab, sectionId, column, rows:[n,...]}
 * or {error}. Accepted: "<tab>'!Z2", "<tab>'!Z2:Z14", "<tab>'!AE5, AE7, AE8", "<tab>!O2:O5",
 * each optionally followed by a note in parentheses. One column only.
 */
function loop2ParseCells_(text) {
  var s = String(text || '').trim().replace(/^'/, '');
  var tabs = Object.keys(LOOP2_TIMER_.sections);
  var tab = null;
  for (var i = 0; i < tabs.length; i++) {
    var t = tabs[i];
    if (s.indexOf(t + "'!") === 0) { tab = t; s = s.slice(t.length + 2); break; }
    if (s.indexOf(t + '!') === 0) { tab = t; s = s.slice(t.length + 1); break; }
  }
  if (!tab) return { error: 'cell list does not start with a known class tab' };
  var paren = s.indexOf('(');
  var cells = (paren >= 0 ? s.slice(0, paren) : s).trim();
  if (!cells) return { error: 'no cells named' };
  var column = null;
  var rows = [];
  var parts = cells.split(',');
  for (var p = 0; p < parts.length; p++) {
    var m = /^([A-Z]{1,3})(\d+)(?::([A-Z]{1,3})(\d+))?$/.exec(parts[p].trim());
    if (!m) return { error: 'cannot read "' + parts[p].trim() + '" as a cell or range' };
    if (m[3] && m[3] !== m[1]) return { error: 'range spans more than one column' };
    if (column && m[1] !== column) return { error: 'cells in more than one column' };
    column = m[1];
    var from = Number(m[2]);
    var to = m[4] ? Number(m[4]) : from;
    if (from < 2 || to < from || to - from > 200) return { error: 'row range out of bounds' };
    for (var r = from; r <= to; r++) {
      if (rows.indexOf(r) >= 0) return { error: 'row ' + r + ' named twice' };
      rows.push(r);
    }
  }
  return { tab: tab, sectionId: LOOP2_TIMER_.sections[tab], column: column, rows: rows };
}

/** Column letters to a 1-based column number. */
function loop2ColNum_(letters) {
  var n = 0;
  for (var i = 0; i < letters.length; i++) n = n * 26 + (letters.charCodeAt(i) - 64);
  return n;
}

/**
 * Builds the post for one batch from the CSV Upload, or explains why it can't.
 * batch: {id, assignment, rowCount, cells}
 */
function loop2PlanBatch_(csv, batch) {
  var cells = loop2ParseCells_(batch.cells);
  if (cells.error) return { error: cells.error };
  if (!batch.assignment) return { error: 'no assignment named' };
  var sheet = csv.getSheetByName(cells.tab);
  if (!sheet) return { error: 'CSV Upload has no tab ' + cells.tab };
  var col = loop2ColNum_(cells.column);
  var header = String(sheet.getRange(1, col).getDisplayValue()).trim();
  var noted = /CSV header:\s*([^)]+)\)/.exec(String(batch.cells));
  var headerOk = header === batch.assignment || (noted && noted[1].trim() === header);
  if (!headerOk) return { error: 'column ' + cells.column + ' header does not match the assignment' };
  var post = [];
  var bad = null;
  var seen = {};
  cells.rows.forEach(function (r) {
    // The stored value, never the formatted text: a cell shown rounded must not post rounded.
    var raw = sheet.getRange(r, col).getValue();
    if (raw === '' || raw === null) return; // a blank cell named in a range is not part of the batch
    var score;
    if (typeof raw === 'number') score = raw;
    else if (/^\d+(\.\d)?$/.test(String(raw).trim())) score = Number(String(raw).trim());
    else { bad = bad || 'row ' + r + ' does not hold a plain number'; return; }
    var uid = String(sheet.getRange(r, 2).getDisplayValue()).trim();
    if (!uid) { bad = bad || 'row ' + r + ' has no Unique User ID'; return; }
    if (seen[uid]) { bad = bad || 'one student is named twice'; return; }
    seen[uid] = true;
    post.push({ school_uid: uid, score: score, row: r });
  });
  if (bad) return { error: bad };
  if (!(batch.rowCount > 0) || post.length !== batch.rowCount) {
    return { error: post.length + ' scores in the named cells, Row count says ' + batch.rowCount };
  }
  return { tab: cells.tab, sectionId: cells.sectionId, assignment: batch.assignment, rows: post };
}

/** Sends one plan in chunks the grades file allows. Returns the joined results. */
function loop2Send_(plan, apply) {
  var results = [];
  var points = null;
  for (var i = 0; i < plan.rows.length; i += SCHOOLOGY_MAX_ROWS_PER_POST_) {
    var chunk = plan.rows.slice(i, i + SCHOOLOGY_MAX_ROWS_PER_POST_).map(function (x) {
      return { school_uid: x.school_uid, score: x.score };
    });
    var out = schoologyPostScores_(plan.sectionId, plan.assignment, chunk, { apply: apply });
    points = out.points;
    results = results.concat(out.results);
  }
  return { points: points, results: results };
}

/** Counts outcomes without names or IDs. */
function loop2Count_(results) {
  var c = { posted: 0, higher: 0, skipped: 0, held: 0, notConfirmed: 0, wouldPost: 0, reasons: [] };
  results.forEach(function (r) {
    var o = String(r.outcome);
    if (o.indexOf('posted, read back') === 0) c.posted++;
    else if (o.indexOf('would post') === 0) c.wouldPost++;
    else if (o.indexOf('skipped: Schoology already holds') === 0) c.higher++;
    else if (o.indexOf('skipped:') === 0) { c.skipped++; if (c.reasons.indexOf(o) < 0) c.reasons.push(o); }
    else if (o.indexOf('NOT CONFIRMED') === 0) c.notConfirmed++;
    else { c.held++; if (c.reasons.indexOf(o) < 0) c.reasons.push(o); }
  });
  return c;
}

function loop2Run_(opts) {
  var apply = opts.apply === true;
  var props = PropertiesService.getScriptProperties();
  var book = SpreadsheetApp.openById(LOOP2_TIMER_.checklistId);
  var ready = book.getSheetByName('Ready batches');
  var last = ready.getLastRow();
  var first = Math.max(2, last - LOOP2_TIMER_.scanRows + 1);
  var values = last >= first ? ready.getRange(first, 1, last - first + 1, 8).getDisplayValues() : [];
  var candidates = [];
  values.forEach(function (v, i) {
    if (String(v[6]).trim() === 'Ready' && String(v[0]).trim()) {
      candidates.push({ sheetRow: first + i, id: String(v[0]).trim(), course: String(v[2]).trim(),
        assignment: String(v[3]).trim(), rowCount: Number(String(v[4]).trim()), cells: String(v[5]) });
    }
  });
  if (apply) props.setProperty('LOOP2_TIMER_LAST', loop2Now_() + ', ' + candidates.length + ' Ready');
  if (!candidates.length) {
    Logger.log('Nothing Ready.');
    if (apply) loop2NoteSafely_(book, 'nothing Ready to post');
    return { ready: 0 };
  }

  var csv = SpreadsheetApp.openById(LOOP2_TIMER_.csvId);
  var reported = JSON.parse(props.getProperty('LOOP2_TIMER_REPORTED') || '{}');
  var plans = [];
  var newSkips = [];
  candidates.forEach(function (b) {
    var plan;
    try { plan = loop2PlanBatch_(csv, b); } catch (e) { plan = { error: 'could not read its cells: ' + e.message }; }
    if (plan.error) {
      Logger.log('Batch ' + b.id + ' stays Ready: ' + plan.error);
      if (reported[b.id] !== plan.error) newSkips.push({ id: b.id, why: plan.error });
      return;
    }
    plan.batch = b;
    plans.push(plan);
  });

  if (!apply) {
    plans.forEach(function (p) {
      Logger.log('Batch ' + p.batch.id + ' (' + p.tab + ', "' + p.assignment + '", ' + p.rows.length + ' rows):');
      try {
        var out = loop2Send_(p, false);
        var c = loop2Count_(out.results);
        Logger.log('  would post ' + c.wouldPost + ', higher in Schoology ' + c.higher + ', held or skipped ' + (c.held + c.skipped) + (c.reasons.length ? ' (' + c.reasons.join('; ') + ')' : ''));
      } catch (e) {
        Logger.log('  could not check: ' + e.message);
      }
    });
    return { ready: candidates.length, postable: plans.length, skipped: newSkips.length };
  }

  if (!plans.length && !newSkips.length) {
    loop2NoteSafely_(book, 'nothing posted; ' + candidates.length + ' Ready batch(es) already reported, left for Duet reconciliation');
    return { ready: candidates.length, postable: 0 };
  }

  var runs = book.getSheetByName('Runs');
  var log = book.getSheetByName('Posted log');
  var audit = book.getSheetByName('Submission audit');
  if (!runs || !log || !audit) throw new Error('The Grading Checklist is missing its Runs, Posted log or Submission audit tab; nothing was posted.');

  // Claim in the Runs tab before any other write.
  var t0 = Date.now();
  var started = loop2Now_();
  var occurrence = 'loop2-timer-' + Utilities.formatDate(new Date(), LOOP2_TIMER_.tz, 'yyyy-MM-dd-HHmmss') + '-' + Utilities.getUuid().slice(0, 8);
  var csvLink = 'https://docs.google.com/spreadsheets/d/' + LOOP2_TIMER_.csvId + '/edit';
  runs.appendRow([started, 'schoology_api_post (timer)', 'CLAIMED. Post ' + plans.length + ' Ready batch(es) through the Schoology API.',
    '', '', csvLink, occurrence, LOOP2_TIMER_.executor, 'open', started, 'Ready batches rows ' + first + '-' + last, '']);
  SpreadsheetApp.flush();

  var did = [];
  var failed = [];
  var waiting = [];
  var stoppedEarly = false;

  try {
  plans.forEach(function (p) {
    var b = p.batch;
    if (Date.now() - t0 > LOOP2_TIMER_.budgetMs) {
      if (!stoppedEarly) failed.push('Stopped claiming batches near the time limit; the rest stay Ready for the next run.');
      stoppedEarly = true;
      return;
    }
    var before = ready.getRange(b.sheetRow, 1, 1, 7).getDisplayValues()[0];
    if (String(before[0]).trim() !== b.id || String(before[6]).trim() !== 'Ready') {
      failed.push(b.id + ': its row moved or changed before posting; not sent');
      return;
    }
    var claim = 'Posting (timer ' + loop2Now_() + ')';
    ready.getRange(b.sheetRow, 7).setValue(claim);
    SpreadsheetApp.flush();
    var check = ready.getRange(b.sheetRow, 1, 1, 7).getDisplayValues()[0];
    if (String(check[0]).trim() !== b.id || String(check[6]).trim() !== claim) {
      failed.push(b.id + ': its row moved or changed while claiming; not sent');
      return;
    }
    var out;
    try {
      out = loop2Send_(p, true);
    } catch (e) {
      var msg = String(e.message).slice(0, 160);
      ready.getRange(b.sheetRow, 7).setValue('Not posted or uncertain: ' + msg + '. Read the gradebook before any retry. (timer ' + loop2Now_() + ')');
      log.appendRow([b.id, loop2Now_(), LOOP2_TIMER_.executor, '0', 'Stopped: ' + msg + '. Read the gradebook before any retry.']);
      failed.push(b.id + ': ' + msg);
      waiting.push('Read the gradebook for batch ' + b.id + ' before any retry.');
      return;
    }
    var c = loop2Count_(out.results);
    var when = loop2Now_();
    var status;
    if (c.notConfirmed > 0) status = 'Partly posted ' + when + ' (timer): ' + c.posted + ' read back, ' + c.notConfirmed + ' NOT CONFIRMED. Read the gradebook before any retry.';
    else if (c.posted === 0 && c.higher === out.results.length) status = 'Already in Schoology (checked ' + when + ', timer)';
    else if (c.posted === 0) status = 'Not posted: ' + c.reasons.join('; ') + ' (timer ' + when + ')';
    else if (c.held + c.skipped > 0) status = 'Partly posted ' + when + ' (timer): ' + c.posted + ' read back; ' + c.reasons.join('; ');
    else status = 'Posted ' + when + ' (timer)';
    ready.getRange(b.sheetRow, 7).setValue(status);
    var notes = p.tab + ', "' + p.assignment + '" (' + out.points + ' pts): ' + c.posted + ' posted and read back' +
      (c.higher ? ', ' + c.higher + ' higher in Schoology (kept)' : '') +
      (c.held + c.skipped ? ', ' + (c.held + c.skipped) + ' held or skipped (' + c.reasons.join('; ') + ')' : '') +
      (c.notConfirmed ? ', ' + c.notConfirmed + ' NOT CONFIRMED' : '') + '.';
    log.appendRow([b.id, when, LOOP2_TIMER_.executor, String(c.posted), notes]);
    if (c.notConfirmed) waiting.push('Read the gradebook for batch ' + b.id + ' (not confirmed rows) before any retry.');
    if (c.held + c.skipped) failed.push(b.id + ': ' + c.reasons.join('; '));

    // Submission audit: rows of this batch whose score read back.
    var postedUids = {};
    out.results.forEach(function (r) { if (String(r.outcome).indexOf('posted, read back') === 0) postedUids[r.school_uid] = true; });
    if (Object.keys(postedUids).length) {
      var aLast = audit.getLastRow();
      var aFirst = Math.max(2, aLast - LOOP2_TIMER_.auditRows + 1);
      var av = audit.getRange(aFirst, 1, aLast - aFirst + 1, 12).getDisplayValues();
      av.forEach(function (row, i) {
        if (postedUids[String(row[5]).trim()] && String(row[6]).trim() === p.assignment && String(row[11]).indexOf('(batch ' + b.id + ')') >= 0) {
          audit.getRange(aFirst + i, 12).setValue('Posted (batch ' + b.id + ', ' + when + ', timer)');
        }
      });
    }
    did.push(b.id + ' ' + c.posted + ' posted' + (c.higher ? ', ' + c.higher + ' higher kept' : ''));
  });
  } catch (e) {
    failed.push('The run stopped: ' + String(e.message).slice(0, 160) + '. A batch left at Posting needs its gradebook read before any retry.');
    waiting.push('Check any batch left at Posting.');
  } finally {
    var noted = false;
    try {
      noted = loop2NoteLastRunDate_(book, started, (did.length ? did.join('; ') + ', read back' : 'nothing posted') +
        (failed.length || newSkips.length ? '; ' + (failed.length + newSkips.length) + ' not posted (see Runs)' : '') +
        ' (Runs, timer row)');
    } catch (e) {
      failed.push('Last run date row not written: ' + String(e.message).slice(0, 120));
    }
    loop2FinishRun_(runs, occurrence, props, reported, newSkips, candidates, did, failed, waiting, csvLink, started, first, last, noted);
  }
  return { ready: candidates.length, posted: did, failed: failed };
}

/**
 * Writes or extends today's Last run date row (newest on top, at row 2), then reads it back.
 * A row for today: adds " | <time> Schoology API timer: <what>" to its IC handoff cell.
 * No row for today: inserts one at row 2 with the date as plain text. Returns true when it reads back.
 */
function loop2NoteLastRunDate_(book, started, what) {
  var sh = book.getSheetByName('Last run date');
  if (!sh) return false;
  var today = String(started).split(' ')[0];
  var line = String(started).split(' ').slice(1).join(' ') + ' Schoology API timer: ' + what + '.';
  var top = sh.getRange(2, 1, 1, 2).getDisplayValues()[0];
  var text;
  if (String(top[0]).trim() === today) {
    var had = String(top[1]).trim();
    text = had ? had + ' | ' + line : line;
    sh.getRange(2, 2).setValue(text);
  } else {
    sh.insertRowBefore(2);
    sh.getRange(2, 1, 1, 2).setValues([["'" + today, line]]);
    text = line;
  }
  SpreadsheetApp.flush();
  var back = sh.getRange(2, 1, 1, 2).getDisplayValues()[0];
  return String(back[0]).replace(/^'/, '') === today && String(back[1]) === text;
}

/** Last run date line for a run that wrote no Runs row; a failure only goes to the log. */
function loop2NoteSafely_(book, what) {
  try { return loop2NoteLastRunDate_(book, loop2Now_(), what); }
  catch (e) { Logger.log('Last run date row not written: ' + e.message); return false; }
}

/** Finishes this run's own Runs row (found by its occurrence id) and keeps the skip list short. */
function loop2FinishRun_(runs, occurrence, props, reported, newSkips, candidates, did, failed, waiting, csvLink, started, first, last, noted) {
  newSkips.forEach(function (s) {
    failed.push(s.id + ' stays Ready for Duet reconciliation: ' + s.why);
    reported[s.id] = s.why;
  });
  var keep = {};
  candidates.forEach(function (b) { if (reported[b.id]) keep[b.id] = reported[b.id]; });
  props.setProperty('LOOP2_TIMER_REPORTED', JSON.stringify(keep));

  var doneText = (did.length ? 'Posted through the Schoology API, each cell read back: ' + did.join('; ') + '.' : 'Nothing posted.') +
    (noted ? ' Today\'s Last run date row updated and read back.' : ' Last run date row not updated.') +
    ' The Posted tab is left to the next Loop 2 run.';
  var rLast = runs.getLastRow();
  var rFirst = Math.max(1, rLast - 50);
  var ids = runs.getRange(rFirst, 7, rLast - rFirst + 1, 1).getDisplayValues();
  var runsRow = null;
  for (var i = ids.length - 1; i >= 0; i--) { if (String(ids[i][0]) === occurrence) { runsRow = rFirst + i; break; } }
  var row = [doneText, failed.join(' | '), waiting.join(' '), csvLink, occurrence,
    LOOP2_TIMER_.executor, waiting.length ? 'partial' : 'done', started, 'Ready batches rows ' + first + '-' + last,
    did.length ? 'posted and read back' : 'checked'];
  if (runsRow) runs.getRange(runsRow, 3, 1, 10).setValues([row]);
  else runs.appendRow([loop2Now_(), 'schoology_api_post (timer)'].concat(row));
  SpreadsheetApp.flush();
}
