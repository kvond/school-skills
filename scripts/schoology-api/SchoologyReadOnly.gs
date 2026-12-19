/**
 * Schoology API, read-only test (Katherine, 2026-12-18: "build the apps script test").
 *
 * What it does: signs requests to the Schoology API as Katherine and lists her
 * course sections (title + id). It sends GET requests only.
 *
 * Why read-only: the API key acts as her, with every permission she has
 * (grades, assignments, messages). This file has no code that can change
 * anything in Schoology. schoologyGet_ refuses any method but GET and any host
 * but api.schoology.com.
 *
 * Setup (Katherine does this herself; nobody else types or sees the secret):
 *   Project Settings (gear) > Script Properties > Add script property
 *     SCHOOLOGY_KEY     = the consumer key from redclayschools.schoology.com/api
 *     SCHOOLOGY_SECRET  = the secret from "Reveal Existing Secret"
 *   Never click "Request NEW API Key" or "Revoke API Key" there.
 *
 * Run: choose testListMySections in the toolbar, then Run. Results are in the
 * Execution log. The secret is never logged.
 *
 * Signing: two-legged OAuth 1.0, PLAINTEXT over HTTPS, as in
 * https://developers.schoology.com/api-documentation/authentication
 * Each request gets a fresh nonce and timestamp. users/me answers 303; the
 * redirect is followed by hand with a new signature, because reusing the same
 * nonce/timestamp gives 401 "Duplicate timestamp/nonce".
 */

var SCHOOLOGY_API_HOST_ = 'api.schoology.com';
var SCHOOLOGY_API_BASE_ = 'https://' + SCHOOLOGY_API_HOST_ + '/v1/';
var SCHOOLOGY_MAX_REDIRECTS_ = 3;
var SCHOOLOGY_MAX_PAGES_ = 10;

/** Reads the key and secret from Script Properties. Throws (without values) if missing. */
function schoologyCredentials_() {
  // Names match in any case and with spaces trimmed (Schoology_Key works too).
  var all = PropertiesService.getScriptProperties().getProperties();
  var key = null, secret = null;
  Object.keys(all).forEach(function (name) {
    var n = String(name).trim().toUpperCase().replace(/[\s-]+/g, '_');
    if (n === 'SCHOOLOGY_KEY') key = all[name];
    if (n === 'SCHOOLOGY_SECRET') secret = all[name];
  });
  if (!key || !secret) {
    throw new Error('Add SCHOOLOGY_KEY and SCHOOLOGY_SECRET in Project Settings > Script Properties first.');
  }
  return { key: String(key).trim(), secret: String(secret).trim() };
}

/** Builds a fresh OAuth 1.0 PLAINTEXT Authorization header (new nonce + timestamp every call). */
function schoologyAuthHeader_(creds) {
  var nonce = Utilities.getUuid().replace(/-/g, '');
  var timestamp = Math.floor(Date.now() / 1000);
  return 'OAuth realm="Schoology API",' +
    'oauth_consumer_key="' + encodeURIComponent(creds.key) + '",' +
    'oauth_token="",' +
    'oauth_nonce="' + nonce + '",' +
    'oauth_timestamp="' + timestamp + '",' +
    'oauth_signature_method="PLAINTEXT",' +
    'oauth_version="1.0",' +
    'oauth_signature="' + encodeURIComponent(creds.secret) + '%26"';
}

/** Turns a path or a Location header into a full https://api.schoology.com URL, or throws. */
function schoologyUrl_(pathOrUrl) {
  var url = /^https?:\/\//i.test(pathOrUrl) ? String(pathOrUrl) : SCHOOLOGY_API_BASE_ + String(pathOrUrl).replace(/^\/+/, '').replace(/^v1\//, '');
  url = url.replace(/^http:\/\//i, 'https://');
  var host = url.replace(/^https:\/\//i, '').split(/[\/?#]/)[0].toLowerCase();
  if (host !== SCHOOLOGY_API_HOST_) {
    throw new Error('Refusing to call a host other than ' + SCHOOLOGY_API_HOST_ + ': ' + host);
  }
  return url;
}

/**
 * GET only. Signs each request, follows 3xx redirects by hand with a new
 * signature, and returns parsed JSON. There is deliberately no method argument.
 */
function schoologyGet_(pathOrUrl, exactCollection) {
  var creds = schoologyCredentials_();
  var url = schoologyUrl_(pathOrUrl);
  for (var hop = 0; hop <= SCHOOLOGY_MAX_REDIRECTS_; hop++) {
    if (exactCollection && (url.split('?')[0].replace(/\/$/, '') !== exactCollection || /#/.test(url))) {
      throw new Error('Refusing a redirect outside the approved collection.');
    }
    var resp = UrlFetchApp.fetch(url, {
      method: 'get',
      headers: { Authorization: schoologyAuthHeader_(creds), Accept: 'application/json' },
      followRedirects: false,
      muteHttpExceptions: true
    });
    var code = resp.getResponseCode();
    if (code >= 300 && code < 400) {
      if (exactCollection) throw new Error('Pilot collection redirected; scope cannot be verified.');
      var headers = resp.getAllHeaders();
      var location = headers.Location || headers.location;
      if (!location) throw new Error('Schoology sent ' + code + ' with no Location.');
      url = schoologyUrl_(Array.isArray(location) ? location[0] : location);
      Utilities.sleep(1100); // keep the next timestamp strictly newer
      continue;
    }
    if (code !== 200) {
      // Path only, query stripped: it names the endpoint for a grade run's log
      // without carrying a response body, enrollment_id or any other query value.
      var error = new Error('Schoology answered HTTP ' + code + ' for ' + url.replace(/\?.*$/, '') + '.');
      error.schoologyHttpStatus = code;
      throw error;
    }
    try { return JSON.parse(resp.getContentText()); }
    catch (e) { throw new Error('Schoology returned invalid JSON.'); }
  }
  throw new Error('Too many redirects from Schoology.');
}

/** Run this. Logs who the key signs in as (id only) and each section's title and id. */
function testListMySections() {
  var me = schoologyGet_('users/me');
  var uid = me.uid || me.id;
  Logger.log('Signed in as Schoology user id ' + uid);

  var sections = [];
  var next = 'users/' + encodeURIComponent(uid) + '/sections?start=0&limit=100';
  for (var page = 0; next && page < SCHOOLOGY_MAX_PAGES_; page++) {
    var data = schoologyGet_(next);
    (data.section || []).forEach(function (s) { sections.push(s); });
    next = data.links && data.links.next ? data.links.next : null;
  }

  Logger.log(sections.length + ' sections:');
  sections.forEach(function (s) {
    Logger.log('- ' + [s.course_title, s.section_title].filter(Boolean).join(' / ') + '  (id ' + s.id + ')');
  });
  return sections.map(function (s) { return { id: s.id, course: s.course_title, section: s.section_title }; });
}
