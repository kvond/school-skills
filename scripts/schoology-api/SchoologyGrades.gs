/**
 * Schoology turn-ins and grades through the API.
 * Katherine, 2026-12-18: "let it read and post grades (remember I can fix these) build it".
 *
 * Needs SchoologyReadOnly.gs in the same project (schoologyGet_ and the signing helpers).
 *
 * What it may do:
 *   - read a section's assignments, enrollments, turn-ins (submissions) and grades (GET);
 *   - write numeric grades to one section's gradebook (PUT sections/{id}/grades), and nothing else.
 *   - add one grade comment, the "feedback is ready" note, to a cell that already holds a
 *     score, re-sending that same score (schoologyPostFeedbackNotes_). Katherine, 2026-12-21:
 *     "yes a memo to them on schoology on the assignment that says feedback is ready for you
 *     to answer"; for Biology Lesson Host follow-ups too, the same day: "Yes, add it".
 * What it never does: delete anything, message anyone, write any other comment, excuse,
 * change an assignment, or call any other write endpoint. schoologyPutGrades_ refuses every
 * other path.
 *
 * Grading rules built in (school-skills grading-manager and scheduled-school-work):
 *   - Only a score the run already computed is posted. This file never estimates.
 *   - The score must already be rounded to the nearest tenth, and 0 <= score <= points possible.
 *   - Never lower a grade: a cell that already holds an equal or higher score is skipped,
 *     and so is a cell marked excused, incomplete or missing. A cell holding a non-number is held.
 *   - Only an active student enrollment whose Unique User ID (school_uid) matches exactly one
 *     student. Students who left the class are not active and are skipped.
 *   - Every posted cell is read back from Schoology. Only a read-back match counts as posted.
 *   - Dry run is the default: nothing is written unless apply is true.
 *
 * Results go in the Execution log and in the returned object. The run that calls this
 * writes the Runs, Posted log and Ready batches rows in the Grading Checklist.
 */

var SCHOOLOGY_MAX_ROWS_PER_POST_ = 60;

/** Pages through a Schoology list. key is the array's name in the response (e.g. 'assignment'). */
function schoologyList_(path, key) {
  var out = [];
  var sep = path.indexOf('?') >= 0 ? '&' : '?';
  var next = path + sep + 'start=0&limit=200';
  for (var page = 0; next && page < SCHOOLOGY_MAX_PAGES_; page++) {
    var data = schoologyGet_(next);
    (data[key] || []).forEach(function (x) { out.push(x); });
    next = data.links && data.links.next ? data.links.next : null;
  }
  return out;
}

function schoologyAssignments_(sectionId) {
  return schoologyList_('sections/' + schoologyId_(sectionId) + '/assignments', 'assignment');
}

/** The one assignment in the section with exactly this title (or this id). Throws otherwise. */
function schoologyFindAssignment_(sectionId, titleOrId) {
  var want = String(titleOrId).trim();
  var all = schoologyAssignments_(sectionId);
  var hits = all.filter(function (a) { return String(a.id) === want || String(a.title).trim() === want; });
  if (hits.length !== 1) {
    throw new Error(hits.length + ' assignments match "' + want + '" in section ' + sectionId + '; need exactly 1.');
  }
  return hits[0];
}

/** Active student enrollments only (admin 0, status 1). */
function schoologyStudents_(sectionId) {
  return schoologyList_('sections/' + schoologyId_(sectionId) + '/enrollments', 'enrollment')
    .filter(function (e) { return String(e.admin) === '0' && String(e.status) === '1'; });
}

/** Current grades for one assignment, by enrollment id. Follows links.next like schoologyList_. */
function schoologyGradesFor_(sectionId, assignmentId) {
  var byEnrollment = {};
  var next = 'sections/' + schoologyId_(sectionId) + '/grades?assignment_id=' + schoologyId_(assignmentId) + '&start=0&limit=200';
  for (var page = 0; next && page < SCHOOLOGY_MAX_PAGES_; page++) {
    var data = schoologyGet_(next);
    ((data.grades && data.grades.grade) || []).forEach(function (g) {
      if (String(g.assignment_id) === String(assignmentId)) byEnrollment[String(g.enrollment_id)] = g;
    });
    next = data.links && data.links.next ? data.links.next : null;
  }
  return byEnrollment;
}

/**
 * One student's grade record, from the bulk read or, if it is not there, read on its own,
 * so a cut-off list can never make a cell look blank. Undefined means Schoology has no record.
 */
function schoologyGradeOf_(byEnrollment, sectionId, assignmentId, enrollmentId) {
  var g = byEnrollment[String(enrollmentId)];
  if (g) return g;
  var data = schoologyGet_('sections/' + schoologyId_(sectionId) + '/grades?assignment_id=' + schoologyId_(assignmentId) + '&enrollment_id=' + schoologyId_(enrollmentId));
  var hit = ((data.grades && data.grades.grade) || []).filter(function (x) {
    return String(x.assignment_id) === String(assignmentId) && String(x.enrollment_id) === String(enrollmentId);
  });
  return hit[0];
}

/**
 * Turn-ins for one assignment: one entry per student with a submission (latest revision).
 * Returns [{school_uid, uid, created, late, draft, num_items}]. Reads only.
 */
function schoologyTurnIns_(sectionId, assignmentTitleOrId) {
  var a = schoologyFindAssignment_(sectionId, assignmentTitleOrId);
  var itemId = a.grade_item_id || a.id;
  var students = schoologyStudents_(sectionId);
  var byUid = {};
  students.forEach(function (e) { byUid[String(e.uid)] = e; });
  var revisions = schoologyList_('sections/' + schoologyId_(sectionId) + '/submissions/' + schoologyId_(itemId), 'revision');
  return revisions.filter(function (r) { return byUid[String(r.uid)]; }).map(function (r) {
    return {
      school_uid: String(byUid[String(r.uid)].school_uid || ''),
      uid: String(r.uid), created: r.created, late: r.late, draft: r.draft, num_items: r.num_items
    };
  });
}

/** PUT to sections/{id}/grades only. No redirects, no other path, no other method. */
function schoologyPutGrades_(sectionId, gradeList) {
  var path = 'sections/' + schoologyId_(sectionId) + '/grades';
  var url = schoologyUrl_(path);
  if (!/\/v1\/sections\/\d+\/grades$/.test(url)) throw new Error('Refusing to write anywhere but a section gradebook.');
  gradeList.forEach(function (g) {
    var keys = Object.keys(g).sort().join(',');
    var plain = keys === 'assignment_id,enrollment_id,grade,type';
    var note = keys === 'assignment_id,comment,comment_status,enrollment_id,grade,type' &&
      g.comment_status === 1 && schoologyIsFeedbackNote_(g.comment);
    if ((!plain && !note) || g.type !== 'assignment') {
      throw new Error('Refusing a grade entry with fields ' + keys + '.');
    }
  });
  var resp = UrlFetchApp.fetch(url, {
    method: 'put',
    contentType: 'application/json',
    payload: JSON.stringify({ grades: { grade: gradeList } }),
    headers: { Authorization: schoologyAuthHeader_(schoologyCredentials_()), Accept: 'application/json' },
    followRedirects: false,
    muteHttpExceptions: true
  });
  // Schoology answers 207 (Multi-Status) with one response_code per grade, in order
  // (seen live Dec 18, 2026: 207 with an inner 204). Returns those inner codes.
  var code = resp.getResponseCode();
  if (code !== 207 && (code < 200 || code > 204)) {
    throw new Error('Schoology answered ' + code + ' to the grade write: ' + resp.getContentText().slice(0, 200));
  }
  if (code !== 207) return gradeList.map(function () { return code; });
  var items;
  try { items = JSON.parse(resp.getContentText()).grades.grade; } catch (e) { items = null; }
  if (!Array.isArray(items) || items.length !== gradeList.length) {
    throw new Error('Schoology answered 207 without one result per grade; read the gradebook back before trying again.');
  }
  return items.map(function (it) { return Number(it.response_code); });
}

/**
 * Posts computed scores for ONE assignment in ONE section.
 * rows: [{school_uid, score}]   opts: {apply: false}
 * Returns {assignment, points, results: [{school_uid, score, was, outcome}]}.
 */
function schoologyPostScores_(sectionId, assignmentTitleOrId, rows, opts) {
  opts = opts || {};
  if (!Array.isArray(rows) || rows.length === 0) throw new Error('No rows to post.');
  if (rows.length > SCHOOLOGY_MAX_ROWS_PER_POST_) throw new Error('More than ' + SCHOOLOGY_MAX_ROWS_PER_POST_ + ' rows; split the batch.');

  var a = schoologyFindAssignment_(sectionId, assignmentTitleOrId);
  var points = Number(a.max_points);
  if (!(points > 0)) throw new Error('Assignment "' + a.title + '" has no points possible in Schoology.');

  var students = schoologyStudents_(sectionId);
  var current = schoologyGradesFor_(sectionId, a.id);
  var seen = {};
  var results = [];
  var toWrite = [];

  rows.forEach(function (row) {
    var sid = String(row.school_uid || '').trim();
    var score = row.score;
    var r = { school_uid: sid, score: score, was: '', outcome: '' };
    results.push(r);
    if (!sid) { r.outcome = 'held: no Unique User ID'; return; }
    if (seen[sid]) { r.outcome = 'held: student listed twice'; return; }
    seen[sid] = true;
    if (typeof score !== 'number' || !isFinite(score)) { r.outcome = 'held: score is not a number'; return; }
    if (Math.round(score * 10) / 10 !== score) { r.outcome = 'held: score not rounded to the nearest tenth'; return; }
    if (score < 0 || score > points) { r.outcome = 'held: score outside 0 to ' + points; return; }
    var match = students.filter(function (e) { return String(e.school_uid || '').trim() === sid; });
    if (match.length !== 1) { r.outcome = 'held: ' + match.length + ' active students match this ID'; return; }
    var enrollmentId = String(match[0].id);
    var g = schoologyGradeOf_(current, sectionId, a.id, enrollmentId);
    if (g && Number(g.exception) > 0) { r.outcome = 'skipped: cell marked excused, incomplete or missing in Schoology (exception ' + g.exception + ')'; return; }
    var has = g && g.grade !== null && g.grade !== undefined && String(g.grade).trim() !== '';
    if (has && !isFinite(Number(g.grade))) { r.outcome = 'held: Schoology cell holds something that is not a number'; return; }
    if (has) r.was = Number(g.grade);
    if (has && Number(g.grade) >= score) { r.outcome = 'skipped: Schoology already holds ' + Number(g.grade); return; }
    r.enrollment_id = enrollmentId;
    r.outcome = opts.apply ? 'writing' : 'would post (dry run)';
    toWrite.push({ type: 'assignment', assignment_id: Number(a.id), enrollment_id: Number(enrollmentId), grade: score });
  });

  if (opts.apply && toWrite.length) {
    var codes = schoologyPutGrades_(sectionId, toWrite);
    Utilities.sleep(1500);
    var after = schoologyGradesFor_(sectionId, a.id);
    var i = 0;
    results.forEach(function (r) {
      if (r.outcome !== 'writing') return;
      var c = codes[i++];
      var g = schoologyGradeOf_(after, sectionId, a.id, r.enrollment_id);
      var now = g && g.grade !== null && g.grade !== undefined && String(g.grade).trim() !== '' ? Number(g.grade) : null;
      r.outcome = now === r.score ? 'posted, read back ' + now : 'NOT CONFIRMED: Schoology answered ' + c + ', read back ' + now;
    });
  }
  results = results.map(function (r) { return { school_uid: r.school_uid, score: r.score, was: r.was, outcome: r.outcome }; });

  Logger.log('"' + a.title + '" (' + points + ' pts), ' + (opts.apply ? 'APPLY' : 'dry run') + ':');
  results.forEach(function (r) {
    Logger.log('- ID ' + r.school_uid + ': ' + r.score + (r.was === '' ? '' : ' (was ' + r.was + ')') + ' -> ' + r.outcome);
  });
  return { assignment: a.title, assignment_id: String(a.id), points: points, results: results };
}

/**
 * The one comment this file may write. slides: slide numbers, e.g. [3, 8, 9].
 * Katherine's words, 2026-12-21: "feedback is ready for you to answer".
 */
function schoologyFeedbackNote_(slides) {
  var list = schoologyNumberList_(slides);
  if (!list.length) throw new Error('A feedback note needs at least one slide number.');
  if (list.length === 1) return 'Feedback is ready for you to answer on slide ' + list[0] + '. Open your notes and answer the comment.';
  return 'Feedback is ready for you to answer on slides ' + schoologyJoinNumbers_(list) + '. Open your notes and answer each comment.';
}

/**
 * The same note for Biology Lesson Host follow-ups (Katherine, 2026-12-21: "Yes, add it").
 * days: [{day: 2, pages: [4, 7]}] -> "Feedback is ready for you to answer on Day 2, pages 4 and 7.
 * Open the lesson and answer each follow-up." Several days are joined with semicolons.
 * day is a lesson day number, or 'Challenge Studio'. A day with no page numbers (an earlier
 * question the Teacher View lists without a page) is named by the day alone, and if any entry
 * for a day has no pages the whole day is named that way: "on Day 1" (Katherine, 2026-12-21:
 * "Add Cycle 09 notes").
 */
function schoologyLessonFeedbackNote_(days) {
  var byDay = {}, order = [], dayOnly = {}, count = 0;
  (days || []).forEach(function (d) {
    var label = d && d.day === 'Challenge Studio' ? 'Challenge Studio'
      : (Number(d && d.day) > 0 && Math.floor(Number(d.day)) === Number(d.day) ? 'Day ' + Number(d.day) : '');
    if (!label) return;
    var pages = schoologyNumberList_(d.pages);
    if (!byDay[label]) { byDay[label] = []; order.push(label); }
    if (!pages.length) dayOnly[label] = true;
    pages.forEach(function (n) { if (byDay[label].indexOf(n) < 0) byDay[label].push(n); });
  });
  if (!order.length) throw new Error('A feedback note needs at least one lesson day.');
  order.sort(function (a, b) { return schoologyDayRank_(a) - schoologyDayRank_(b); });
  var parts = order.map(function (label) {
    if (dayOnly[label]) { count += 2; return label; }
    var pages = byDay[label].sort(function (a, b) { return a - b; });
    count += pages.length;
    return label + ', page' + (pages.length === 1 ? ' ' : 's ') + schoologyJoinNumbers_(pages);
  });
  return 'Feedback is ready for you to answer on ' + parts.join('; ') + '. Open the lesson and answer ' +
    (count === 1 ? 'the follow-up.' : 'each follow-up.');
}

function schoologyDayRank_(label) { return label === 'Challenge Studio' ? 1000 : Number(label.replace('Day ', '')); }

function schoologyNumberList_(nums) {
  var list = (nums || []).map(Number).filter(function (n) { return n > 0 && Math.floor(n) === n; });
  return list.filter(function (n, i) { return list.indexOf(n) === i; }).sort(function (a, b) { return a - b; });
}

/** [3] -> "3"; [3, 8] -> "3 and 8"; [3, 8, 9] -> "3, 8 and 9". */
function schoologyJoinNumbers_(list) {
  if (list.length === 1) return String(list[0]);
  return list.slice(0, -1).join(', ') + ' and ' + list[list.length - 1];
}

function schoologyIsFeedbackNote_(text) {
  var t = String(text);
  return /^Feedback is ready for you to answer on slides? [0-9][0-9, and]*\. Open your notes and answer (the|each) comment\.$/.test(t) ||
    /^Feedback is ready for you to answer on (Day [0-9]+|Challenge Studio)(, pages? [0-9][0-9, and]*)?(; (Day [0-9]+|Challenge Studio)(, pages? [0-9][0-9, and]*)?)*\. Open the lesson and answer (the|each) follow-up\.$/.test(t);
}

/**
 * Adds the "feedback is ready" note to ONE assignment's cells in ONE section, after the
 * run has posted Slides comments on those students' copies, or after Biology Lesson Host
 * follow-ups went up for them.
 * rows: [{school_uid, slides: [3, 8]}] for Slides copies, or
 *       [{school_uid, days: [{day: 2, pages: [4, 7]}]}] for Lesson Host follow-ups.
 * opts: {apply: false}
 * The note is shown to the student (comment_status 1). The cell's score is re-sent unchanged,
 * so a cell with no score yet is held (post that note by hand in the gradebook). A cell that
 * already holds another comment is held, so nothing Katherine wrote is overwritten.
 * Returns {assignment, results: [{school_uid, note, outcome}]}. Every written note is read back.
 */
function schoologyPostFeedbackNotes_(sectionId, assignmentTitleOrId, rows, opts) {
  opts = opts || {};
  if (!Array.isArray(rows) || rows.length === 0) throw new Error('No rows to post.');
  if (rows.length > SCHOOLOGY_MAX_ROWS_PER_POST_) throw new Error('More than ' + SCHOOLOGY_MAX_ROWS_PER_POST_ + ' rows; split the batch.');
  var a = schoologyFindAssignment_(sectionId, assignmentTitleOrId);
  var students = schoologyStudents_(sectionId);
  var current = schoologyGradesFor_(sectionId, a.id);
  var seen = {}, results = [], toWrite = [];

  rows.forEach(function (row) {
    var sid = String(row.school_uid || '').trim();
    var r = { school_uid: sid, note: '', outcome: '' };
    results.push(r);
    if (!sid) { r.outcome = 'held: no Unique User ID'; return; }
    if (seen[sid]) { r.outcome = 'held: student listed twice'; return; }
    seen[sid] = true;
    if (row.days && row.slides) { r.outcome = 'held: give slides or days, not both'; return; }
    try { r.note = row.days ? schoologyLessonFeedbackNote_(row.days) : schoologyFeedbackNote_(row.slides); }
    catch (e) { r.outcome = row.days ? 'held: no lesson day' : 'held: no slide numbers'; return; }
    var match = students.filter(function (e) { return String(e.school_uid || '').trim() === sid; });
    if (match.length !== 1) { r.outcome = 'held: ' + match.length + ' active students match this ID'; return; }
    var enrollmentId = String(match[0].id);
    var g = schoologyGradeOf_(current, sectionId, a.id, enrollmentId);
    if (g && Number(g.exception) > 0) { r.outcome = 'held: cell marked excused, incomplete or missing'; return; }
    var has = g && g.grade !== null && g.grade !== undefined && String(g.grade).trim() !== '' && isFinite(Number(g.grade));
    if (!has) { r.outcome = 'held: no score in the cell yet; add the note by hand in the gradebook'; return; }
    var old = String((g && g.comment) || '').trim();
    if (old === r.note) { r.outcome = 'skipped: note already there'; return; }
    if (old && !schoologyIsFeedbackNote_(old)) { r.outcome = 'held: cell already has another comment'; return; }
    r.enrollment_id = enrollmentId;
    r.outcome = opts.apply ? 'writing' : 'would post (dry run)';
    toWrite.push({ type: 'assignment', assignment_id: Number(a.id), enrollment_id: Number(enrollmentId),
      grade: Number(g.grade), comment: r.note, comment_status: 1 });
  });

  if (opts.apply && toWrite.length) {
    var codes = schoologyPutGrades_(sectionId, toWrite);
    Utilities.sleep(1500);
    var after = schoologyGradesFor_(sectionId, a.id);
    var i = 0;
    results.forEach(function (r) {
      if (r.outcome !== 'writing') return;
      var c = codes[i++];
      var g = schoologyGradeOf_(after, sectionId, a.id, r.enrollment_id);
      var now = String((g && g.comment) || '').trim();
      r.outcome = now === r.note ? 'posted, read back' : 'NOT CONFIRMED: Schoology answered ' + c + ', read back "' + now.slice(0, 40) + '"';
    });
  }
  results = results.map(function (r) { return { school_uid: r.school_uid, note: r.note, outcome: r.outcome }; });
  Logger.log('Feedback notes on "' + a.title + '", ' + (opts.apply ? 'APPLY' : 'dry run') + ':');
  results.forEach(function (r) { Logger.log('- ID ' + r.school_uid + ' -> ' + r.outcome); });
  return { assignment: a.title, assignment_id: String(a.id), results: results };
}

/** Section and assignment ids are digits only. */
function schoologyId_(id) {
  var s = String(id).trim();
  if (!/^\d+$/.test(s)) throw new Error('Not a Schoology id: ' + s);
  return s;
}

/**
 * Run this for a one-score test. It reads the Script Property GRADE_TEST, JSON like
 *   {"section":"8509076521","assignment":"Week 14 Blood Spatter","school_uid":"...","score":92.3,"apply":false}
 * so no student ID or score is ever written into code. Dry run unless "apply":true.
 */
function runGradeTest() {
  var raw = PropertiesService.getScriptProperties().getProperty('GRADE_TEST');
  if (!raw) throw new Error('Add a GRADE_TEST script property first.');
  var t = JSON.parse(raw);
  return schoologyPostScores_(t.section, t.assignment, [{ school_uid: t.school_uid, score: t.score }], { apply: t.apply === true });
}

/** Run this to read turn-ins for the assignment named in GRADE_TEST (counts and times only). */
function runTurnInTest() {
  var t = JSON.parse(PropertiesService.getScriptProperties().getProperty('GRADE_TEST') || '{}');
  var list = schoologyTurnIns_(t.section, t.assignment);
  Logger.log(list.length + ' turn-ins for "' + t.assignment + '":');
  list.forEach(function (x) {
    Logger.log('- ID ' + x.school_uid + ' at ' + new Date(Number(x.created) * 1000).toISOString() + (String(x.late) === '1' ? ' (late)' : '') + (String(x.draft) === '1' ? ' (draft)' : ''));
  });
  return list;
}

/** Read-only check of the response shapes: field names and counts, no student data. */
function probeSchoologyShapes() {
  var me = schoologyGet_('users/me');
  var sections = schoologyList_('users/' + encodeURIComponent(me.uid || me.id) + '/sections', 'section');
  sections.forEach(function (s) {
    var as = schoologyAssignments_(s.id);
    var studs = schoologyStudents_(s.id);
    Logger.log(s.course_title + ' / ' + s.section_title + ' (' + s.id + '): ' + as.length + ' assignments, ' + studs.length + ' active students');
    if (!as.length) return;
    var a = as[as.length - 1];
    Logger.log('  assignment fields: ' + Object.keys(a).join(','));
    if (studs.length) Logger.log('  enrollment fields: ' + Object.keys(studs[0]).join(','));
    var gd = schoologyGet_('sections/' + s.id + '/grades?assignment_id=' + a.id);
    var gl = (gd.grades && gd.grades.grade) || [];
    Logger.log('  grades top: ' + Object.keys(gd).join(',') + '; ' + gl.length + ' grades' + (gl.length ? '; grade fields: ' + Object.keys(gl[0]).join(',') : ''));
    var sd = schoologyGet_('sections/' + s.id + '/submissions/' + (a.grade_item_id || a.id) + '?start=0&limit=200');
    var rl = sd.revision || [];
    Logger.log('  submissions top: ' + Object.keys(sd).join(',') + '; ' + rl.length + ' revisions' + (rl.length ? '; fields: ' + Object.keys(rl[0]).join(',') : ''));
  });
}
