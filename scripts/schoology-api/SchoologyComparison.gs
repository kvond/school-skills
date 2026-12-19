/**
 * Private, manual parity probe for the four configured sections. No Schoology or
 * Google writes, no attachment downloads, no triggers. Compare aggregate data only.
 */
var SCHOOLOGY_PILOT_ROLES_ = ['biology', 'anatomy', 'forensicsA2', 'forensicsA3'];
var SCHOOLOGY_PILOT_LIMIT_ = 100;

function schoologyPilotId_(v) {
  var s = String(v === undefined || v === null ? '' : v);
  if (!/^[1-9][0-9]{0,19}$/.test(s) || (typeof v === 'number' && !Number.isSafeInteger(v))) {
    throw new Error('Missing or invalid numeric identifier.');
  }
  return s;
}

function schoologyPilotCount_(v) {
  var s = String(v === undefined || v === null ? '' : v);
  if (!/^(0|[1-9][0-9]*)$/.test(s) || !Number.isSafeInteger(Number(s))) {
    throw new Error('Missing or invalid count.');
  }
  return Number(s);
}

/**
 * Config is server-side. IDs are from the signed-in teacher's independent baseline;
 * never discover target sections by scanning all courses or matching names.
 */
function schoologyPilotConfiguration_() {
  var raw = PropertiesService.getScriptProperties().getProperty('SCHOOLOGY_PILOT_SECTIONS');
  if (!raw) throw new Error('SCHOOLOGY_PILOT_SECTIONS is not configured.');
  var config;
  try { config = JSON.parse(raw); } catch (e) { throw new Error('Invalid pilot configuration JSON.'); }
  var sections = config && config.sections;
  var window = config && config.window;
  if (!sections || typeof sections !== 'object' || Array.isArray(sections) ||
      Object.keys(sections).length !== SCHOOLOGY_PILOT_ROLES_.length) {
    throw new Error('Configure exactly Biology, Anatomy, Forensics A2 and Forensics A3.');
  }
  if (!window || typeof window !== 'object' || Object.keys(window).length !== 2) {
    throw new Error('Configure one comparison window in Unix seconds.');
  }
  var from = schoologyPilotCount_(window.from), until = schoologyPilotCount_(window.until);
  if (!from || from >= until || until > Math.floor(Date.now() / 1000) || until - from > 31 * 86400) {
    throw new Error('Window must be complete, nonempty and at most 31 days.');
  }
  var seen = Object.create(null);
  return SCHOOLOGY_PILOT_ROLES_.map(function (role) {
    var entry = sections[role];
    if (!entry || typeof entry !== 'object' || Array.isArray(entry)) {
      throw new Error('Missing pilot section configuration.');
    }
    var id = schoologyPilotId_(entry.sectionId);
    if (seen[id]) throw new Error('Pilot section IDs must be distinct.');
    seen[id] = true;
    var approvedFields = ['sectionId', 'assignmentId', 'gradeItemId', 'submissionSource', 'baseline'];
    if (Object.keys(entry).some(function (field) { return approvedFields.indexOf(field) === -1; })) {
      throw new Error('Unexpected pilot configuration field.');
    }
    var modes = ['native_dropbox', 'drive', 'lti', 'unknown'];
    if (modes.indexOf(entry.submissionSource) === -1) throw new Error('Set an explicit submission source.');
    var result = { role: role, sectionId: id, assignmentId: schoologyPilotId_(entry.assignmentId),
      gradeItemId: schoologyPilotId_(entry.gradeItemId), submissionSource: entry.submissionSource,
      window: { from: from, until: until }, baseline: null };
    if (entry.baseline !== undefined) {
      var b = entry.baseline;
      if (!b || typeof b !== 'object' || Array.isArray(b) || Object.keys(b).length !== 3) {
        throw new Error('Invalid pilot browser baseline.');
      }
      result.baseline = {
        activeMemberCount: schoologyPilotCount_(b.activeMemberCount),
        submittedMemberCount: schoologyPilotCount_(b.submittedMemberCount),
        latestSubmittedAt: b.latestSubmittedAt === null ? null : schoologyPilotCount_(b.latestSubmittedAt)
      };
      if ((result.baseline.latestSubmittedAt === null) !== (result.baseline.submittedMemberCount === 0) ||
          (result.baseline.latestSubmittedAt !== null && (result.baseline.latestSubmittedAt < from || result.baseline.latestSubmittedAt >= until))) throw new Error('Inconsistent pilot browser baseline.');
    }
    return result;
  });
}

/** Follow only same-collection next links; a partial page set can never be a zero. */
function schoologyPilotList_(path, member, params) {
  var key = SCHOOLOGY_API_BASE_ + path.replace(/\/$/, '');
  var next = path + '?start=0&limit=' + SCHOOLOGY_PILOT_LIMIT_ + (params || '');
  var seen = Object.create(null), result = [], total = null;
  for (var page = 0; next; page++) {
    if (page >= SCHOOLOGY_MAX_PAGES_) throw new Error('Pilot page limit reached.');
    var url = schoologyUrl_(next);
    var queryNames = Object.create(null);
    (url.split('?')[1] || '').split('&').filter(Boolean).forEach(function (part) {
      var name = part.split('=')[0];
      if (!/^[a-z_]+$/.test(name) || queryNames[name]) throw new Error('Invalid or duplicate pilot query name.');
      queryNames[name] = true;
    });
    // Reassert invariant filters when a pagination link carries only offset/limit.
    var required = (params || '').split('&').filter(Boolean);
    required.forEach(function (filter) {
      var name = filter.split('=')[0], query = url.split('?')[1] || '';
      var matches = query.split('&').filter(function (p) { return p.split('=')[0] === name; });
      if (matches.length === 1 && matches[0] === filter) return;
      if (matches.length) throw new Error('Unexpected pilot pagination filter.');
      url += (query ? '&' : '?') + filter;
    });
    if (url.split('?')[0].replace(/\/$/, '') !== key || seen[url] || /#/.test(url)) {
      throw new Error('Unexpected pilot pagination link.');
    }
    seen[url] = true;
    var data = schoologyGet_(url, key);
    if (!data || !Array.isArray(data[member])) throw new Error('Unrecognized pilot collection response.');
    if (data.total !== undefined) {
      var n = schoologyPilotCount_(data.total);
      if (total !== null && total !== n) throw new Error('Pilot collection changed during read.');
      total = n;
    }
    result = result.concat(data[member]);
    next = data.links && data.links.next || null;
    if (next !== null && typeof next !== 'string') throw new Error('Invalid pilot pagination link.');
  }
  if (total !== null && total !== result.length) throw new Error('Incomplete pilot collection.');
  return result;
}

function schoologyPilotCheck_(fn) {
  try { return { status: 'verified', value: fn() }; }
  catch (e) {
    // Never include raw payloads, URLs, IDs or error text from Schoology here.
    var label = e && e.schoologyHttpStatus;
    return { status: 'unverified', reason: Number.isInteger(label) ? 'HTTP ' + label : 'Incomplete or invalid read' };
  }
}

function schoologyPilotSection_(cfg) {
  var realm = 'sections/' + cfg.sectionId;
  var row = { role: cfg.role, sectionId: cfg.sectionId, assignmentId: cfg.assignmentId,
    gradeItemId: cfg.gradeItemId };
  row.enrollments = schoologyPilotCheck_(function () {
    var seen = Object.create(null), count = 0;
    schoologyPilotList_(realm + '/enrollments', 'enrollment', '&enrollment_status=1').forEach(function (e) {
      var id = schoologyPilotId_(e.id), status = String(e.status), admin = String(e.admin);
      if (seen[id] || !/^[1-5]$/.test(status) || !/^[01]$/.test(admin)) {
        throw new Error('Invalid or duplicate enrollment.');
      }
      seen[id] = true;
      if (status === '1' && admin === '0') count++;
    });
    return count;
  });
  var nativeDropboxEnabled = false;
  row.gradeItem = schoologyPilotCheck_(function () {
    var seen = Object.create(null), found = false;
    schoologyPilotList_(realm + '/grade_items', 'assignment').forEach(function (a) {
      // Only the configured item is validated. Unrelated rows may legitimately carry
      // grade_item_id 0 (a manually added grade column) and must not fail the read.
      if (String(a.id) !== cfg.assignmentId && String(a.grade_item_id) !== cfg.gradeItemId) return;
      var id = schoologyPilotId_(a.id), grade = schoologyPilotId_(a.grade_item_id);
      if (id === cfg.assignmentId || grade === cfg.gradeItemId) {
        if (id !== cfg.assignmentId || grade !== cfg.gradeItemId || seen[grade] || a.type !== 'assignment') {
          throw new Error('Configured assignment and grade item did not map uniquely.');
        }
        seen[grade] = true;
        found = true;
        nativeDropboxEnabled = String(a.allow_dropbox) === '1';
      }
    });
    if (!found) throw new Error('Configured item not found.');
    return 'matched';
  });
  row.submissions = { status: 'unverified', reason: 'Assignment and grade-item IDs not verified' };
  if (row.gradeItem.status === 'verified' && (cfg.submissionSource !== 'native_dropbox' || !nativeDropboxEnabled)) {
    row.submissions.reason = 'Submission source not verified as native Dropbox; check signed-in Schoology';
  }
  if (row.gradeItem.status === 'verified' && cfg.submissionSource === 'native_dropbox' && nativeDropboxEnabled) {
    row.submissions = schoologyPilotCheck_(function () {
      var latestByMember = Object.create(null), latest = null;
      schoologyPilotList_(realm + '/submissions/' + cfg.gradeItemId + '/', 'revision',
        '&all_revisions=1&with_attachments=0').forEach(function (r) {
        var draft = String(r.draft);
        if (!/^[01]$/.test(draft)) throw new Error('Invalid submission state.');
        if (draft === '1') return;
        var member = schoologyPilotId_(r.uid);
        var submitted = schoologyPilotCount_(r.created);
        if (!submitted) throw new Error('Missing submission timestamp.');
        if (submitted < cfg.window.from || submitted >= cfg.window.until) return;
        if (!latestByMember[member] || submitted > latestByMember[member]) latestByMember[member] = submitted;
        if (latest === null || submitted > latest) latest = submitted;
      });
      return { submittedMemberCount: Object.keys(latestByMember).length, latestSubmittedAt: latest };
    });
  }
  row.comparison = { status: 'unverified' };
  if (row.enrollments.status === 'verified' && row.gradeItem.status === 'verified' && row.submissions.status === 'verified') {
    if (!cfg.baseline) row.comparison.status = 'baseline_required';
    else {
      var differences = [];
      if (row.enrollments.value !== cfg.baseline.activeMemberCount) differences.push('activeMemberCount');
      if (row.submissions.value.submittedMemberCount !== cfg.baseline.submittedMemberCount) differences.push('submittedMemberCount');
      if (row.submissions.value.latestSubmittedAt !== cfg.baseline.latestSubmittedAt) differences.push('latestSubmittedAt');
      row.comparison = { status: differences.length ? 'mismatch' : 'matched', differences: differences };
    }
  }
  return row;
}

/** Manually run in the existing private Schoology API read-only project. */
function testCompareFourSchoologySections() {
  var config = schoologyPilotConfiguration_();
  var report = { checkedAt: new Date().toISOString(), window: config[0].window, sections: config.map(schoologyPilotSection_) };
  Logger.log(JSON.stringify(report));
  return report;
}
