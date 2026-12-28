---
name: lesson-site-release
description: "For Claude Duet, run in Claude in Chrome in Katherine's UD Chrome on her Windows computer, signed in to her Red Clay account, started by her message. Three jobs on the Biology class lesson web app (Apps Script project 'Lesson Host', named 'biology Lessons Class HTMLs' before 2026-11-23). (1) Go-live: put a staged lesson release live, only when a release prompt with Katherine's yes for that one release is handed over; covers finding which web app deployment the Schoology link uses, the stop checks, new code on the existing deployment, importing the bundle, checking the pages, and rollback. (2) Daily check: a read-only look at the contents page and every day link, with a short report of problems. (3) Live-version reading: a read-only exact source snapshot of the numbered Schoology-serving deployment, with per-file hashes; editor HEAD alone cannot verify the deployed version. Triggers - \"go live\", \"make the lesson live\", \"release the lesson bundle\", \"importBundle\", \"daily lesson site check\", \"check the class site\", \"which deployment does Schoology use\", \"several deployments\", \"live-version reading\", \"is the backup the live script\"."
---

# lesson-site-release: go-lives and the daily check for the class lesson site

Katherine asked for this skill on 2026-11-22, in her words: "if you give me an
extension for school claude it can check every day from there. I just need a
skill written up and handed to me and posted to git hub." It was written the
same night, after School Claude stopped a go-live safely because the project had
three active web app deployments instead of one.

This skill is for **Claude Duet**, working in Claude in Chrome in Katherine's UD
(udel) Chrome on her Windows computer (Katherine, 2026-12-03: School Claude is
retired). School Claude is paused (2026-12-10). The Apps Script editor and the class site open only for her Red Clay
Google account, so that Chrome must be signed in to it. If the editor or the
class site shows a sign-in page or a "no access" page there, stop and tell her
which; never type a password and never switch to another profile. A scheduled
run cannot drive her Chrome, so every job here starts from her message or tap.
Read this skill only from `kvond/school-skills` on GitHub
`main` at `skills/lesson-site-release/SKILL.md` (Katherine, 2026-11-28). Building and staging pages is a different skill, `skills/vt-lesson-site/`. This
skill only releases what was staged there and checks what is live.

Lesson Host files moved 2026-12-02: `lesson-site-backups/`, `tools/lesson-host/`, `release/` and `scripts/lesson_host_live_check.py` are in the private repo `kvond/lesson-host` (the live check script once lesson-host PR #1 merges). Paths below are relative to that repo.

## 1. The system, in the terms this skill uses

| Term | What it means here |
|---|---|
| Project | The Apps Script project `Lesson Host` in the Red Clay account, named `biology Lessons Class HTMLs` before 2026-11-23. Editor: `https://script.google.com/home/projects/PRIVATE-ID/edit` |
| Code.gs | The project's one script file. It holds the web page code and the functions `importBundle`, `rollback` and `versions`. |
| Deployment | A published web app address for the project, of the form `https://script.google.com/a/macros/redclay.k12.de.us/s/<deployment id>/exec`. Each deployment is pinned to one numbered version of the code. Editing a deployment to a new version keeps its address. Creating a new deployment makes a new address. |
| Bundle | A zip of lesson pages, pictures and `manifest.json`, staged in Katherine's Drive. `importBundle(zipId, sha256)` checks the zip's SHA-256 checksum, unpacks it into a new version folder, and switches the live pointer to it. |
| Live pointer | The script properties that name the version folder being served and the one before it. Code up to the 2026-11-22 go-live script uses `CURRENT` and `PREVIOUS`. The script in `tools/lesson-host/Code.gs` (from PR #116 on) uses one property, `VERSION_POINTERS`, and never writes `CURRENT` or `PREVIOUS`. The live code pasted 2026-11-26 (`lesson-site-backups/2026-11-26-live-code/`) uses `CURRENT_V2` and `PREVIOUS_V2` instead, and never writes `CURRENT`, `PREVIOUS` or `VERSION_POINTERS`. `rollback()` swaps the two names in whichever pointer the running code uses. |
| Contents page | What the address shows with no `?lesson=` on the end: the list of lessons with their Day links. |
| Release prompt | A message written for one release, which hands the Chrome session the Drive file IDs, the checksum, the expected `Now serving` line and the page checks for that release. It is Katherine's yes for that one release and for nothing else. |

### Which deployments one import changes

All deployments of a project share the same script properties, but a
deployment runs only the code version it is pinned to, so new code reaches only
the deployment you edit. `importBundle` and `rollback` run from the editor, with
the editor's saved code.

- While every deployment and the editor run code that reads `CURRENT` (up to
  the 2026-11-22 go-live script), an import or rollback switches `CURRENT`, and
  **every deployment serves the new lessons at the same moment**.
- Once the editor holds the `VERSION_POINTERS` script (`tools/lesson-host/Code.gs`
  from PR #116 on), an import or rollback writes only `VERSION_POINTERS`. Only
  deployments pinned to that script follow it. A deployment still pinned to
  older code keeps serving the lessons `CURRENT` named at cutover, so its
  address and the Schoology address can show different lessons. See
  `tools/lesson-host/README.md`, "Cutover with several deployments".

Before that cutover, a deployment pinned to older code still serves the new
lessons, but with the older code's behavior. After it, the deployment serves
the cutover-time lessons.

### Known builds of Code.gs

What a deployment does depends on which build its pinned version holds. The
builds known so far (copies in `lesson-site-backups/2026-11-21/`,
`lesson-site-backups/2026-11-26-live-code/` and `tools/lesson-host/`):

| Build | Lines | Live pointer it reads | Save lock (`function writeRecordsHeld_`) | Contents page |
|---|---|---|---|---|
| Original (`script-lock-fix/Code.original.gs`) | 621 | `CURRENT` | no | plain list |
| Lock fix only (`script-lock-fix/Code.lockfix-only.gs`) | 628 | `CURRENT` | yes | plain list |
| Staged 2026-11-20 (`golive-staged-2026-11-20/Code.gs`) | 637 | `CURRENT` | yes | Day links |
| Go-live 2026-11-22 (`golive-2026-11-22/Code-golive-2026-11-22.txt`) | 648 | `CURRENT` | yes | Day links and SageModeler column |
| Repo script (`tools/lesson-host/Code.gs`, PR #116) | 659 | `VERSION_POINTERS` | yes | Day links and SageModeler column |
| Live code pasted 2026-11-26 (`2026-11-26-live-code/Code.gs`; most likely deployment version 9, dated Nov 23, under which the 2026-11-24 Codex release imported its lessons [inferred]) | 748 | `CURRENT_V2` (falls back to `CURRENT` before its first import) | yes | Day links and "Model for exploration" column |

The 748-line live code and the 659-line repo script read different pointers, so
they are not interchangeable: putting the repo script on a deployment now would
serve the lessons from before the first `CURRENT_V2` import. Do not deploy either
over the other until they are reconciled; that needs Katherine's decision.

**The contents page does not tell you the build.** The 648-line go-live build
and the 659-line repo script look the same but read different pointers, so
after cutover the first can show frozen lessons while looking current. The
628-line build looks like the original but has the save lock. Only the pinned
version's own code tells you its pointer and its save lock; §4 says how to read
it. A build not in this table is "unknown": report its line count and markers,
and do not guess.

An older deployment that students still use is a problem when its build lacks
the save lock (two students saving in the same moment can overwrite each other's
records in the shared data sheet) or reads a different pointer from the
Schoology deployment (students see different lessons). That is why §4 asks
Katherine what to do with each other deployment.

## 2. NEVER, in either job

- Never open the `Lesson host roster` sheet or the `Lesson host data` sheet.
- Never open any student's saved work.
- Never change sharing on anything.
- Never change `appsscript.json`.
- Never restore a version from Project history. Read a version's code there
  only to identify it (§4).
- Never create a NEW deployment. A new deployment makes a new address and
  breaks the Schoology link.
- Never archive or delete a deployment without Katherine's yes for that
  deployment.
- Never edit script properties by hand.
- Never publish, post or edit anything in Schoology or Infinite Campus. Reading
  a Schoology link is allowed; changing one is not.
- Never type or save answers as a real student, and never press a release,
  mark or flag control on a lesson page.
- Never request access to a file or project. If a page says "You need access",
  stop and report which account Chrome is signed in as.

## 3. Find the deployment Schoology uses (read only)

Do this at the start of every go-live, and in a daily check whenever §8's
"known deployments" table is blank or the check finds more than one deployment.

1. Open Deploy → Manage deployments in the project editor. Write down every
   active web app deployment: its description, its version number, its date,
   and the last 6 characters of its deployment id. Close the dialog without
   changing anything.
2. Open the Biology course in Schoology (Katherine's teacher view). Find the
   lesson site link students use, in the course Materials or wherever it sits.
   Read the link's address without clicking anything that edits it: hover it,
   or open its details view, and copy the address text.
3. Match the deployment id in that address (the part between `/s/` and
   `/exec`) to one of the deployments from step 1.
4. Report what you found:
   - **One match:** that deployment is the Schoology deployment. Use only it.
   - **No match**, or the Schoology link points somewhere other than a
     `script.google.com/a/macros/redclay.k12.de.us/s/.../exec` address: stop
     and report the address you found.
   - **More than one Biology lesson link with different deployment ids:** stop
     and report each link's title, where it sits in Schoology, and its id's last
     6 characters.

## 4. The other deployments: what to do in each case

Before a go-live, and after its import, check each deployment that is not the
Schoology deployment. A matching contents page is not enough (§1, "Known
builds"): identify each deployment by its pinned version.

1. In Deploy → Manage deployments (read only), write down each deployment's
   version number, and the Schoology deployment's.
2. Open the editor's Project history (the clock icon on the left). Open each of
   those version numbers and read its `Code.gs`: the line count, and whether it
   contains `VERSION_POINTERS` and `function writeRecordsHeld_`. Match it to the
   "Known builds" table. Close it without restoring anything (§2).
3. Open the deployment's address in a new tab and look at its contents page
   only, so you can report what students would see.

Then:

| What you find | What to do |
|---|---|
| Same version number as the Schoology deployment | Nothing. Report it as matching, with its version number. |
| A different version that is a known build | Do not change it. Report its version number, its build from the table, the pointer it reads, whether it has the save lock, and what its contents page shows. If its pointer differs from the Schoology deployment's, say that it will show different lessons after the import. Ask Katherine one question: move it to the same new version as the Schoology deployment (its address is kept), or archive it if no one uses it. |
| A version you could not open, or a build not in the table | Do not change it. Report it as "unverified", with its version number, line count and markers if you saw them. Do not say whether it has the save lock. Ask Katherine the same question. |
| It shows an error or a blank page after the import | Do not fix it. Report it. If it is not the Schoology deployment, the go-live continues. |
| You cannot tell which deployment Schoology uses | Stop the go-live before any change (§3). |

Moving another deployment to a new version, and archiving one, each need
Katherine's yes for that deployment by its name or id ending. A yes to the
release covers only the Schoology deployment.

## 5. Go-live (only with a release prompt)

A go-live runs only when a release prompt is handed to you. The release prompt
supplies the specifics; this section is the order and the stop rules. If the
release prompt and this section disagree, stop and report the difference.

### 5.1 Stop checks (read only)

Confirm all of these before changing anything:

a. Chrome is signed in to the Red Clay account, and the project editor opens.
b. The project's files are `Code.gs`, `appsscript.json` and `C09ConceptFeedback`,
   and no others. `C09ConceptFeedback` posts Cycle 09 concept feedback at
   dismissal; it was added to the live project on 2026-12-01 by the release in
   `release/c09-conceptual-feedback/`. Leave it as it is unless the release
   prompt names it. Any other file, including a `Join` file left over from §5.3,
   means stop.
c. `Code.gs` is one of the "known before" versions the release prompt lists,
   by line count and by the marker functions it names. Write down which.
d. §3 found exactly one Schoology deployment. Write down its address and its
   current version number.
e. §4 has been done for every other deployment, and nothing in it says stop.
f. The release prompt carries the "Bundle is complete" line from the
   question-details check for this zip (§7). If it does not, stop: the import
   would leave the Biology answers sheet's Day, Page, Kind and Question cells
   blank.
g. Verify the exact Schoology-serving deployment version and its saved snapshot (§9)
   before changing anything. Run the comparison with the version just read from the
   deployment. No exact version-bound snapshot or mismatch means stop; editor HEAD
   and marker counts are not enough.

If any check fails, stop and report exactly what you saw. Change nothing.

### 5.2 New code on the Schoology deployment (only when the release prompt includes code)

1. Open the new code file named in the release prompt, select all its text and
   copy it.
2. In the editor open `Code.gs`, select all, paste to replace, and save.
3. Confirm the save shows no error, the line count matches the release prompt,
   and the marker functions it lists are present. If not, undo back to the old
   text, save, stop and report.
4. Deploy → Manage deployments → select the **Schoology deployment** → Edit
   (pencil) → Version: New version → the description from the release prompt →
   Deploy. Do not change "Execute as" or "Who has access".
5. Confirm the address is the same as in 5.1d. If it changed, stop and report.

Do not edit any other deployment here. §4 decides those.

### 5.3 Join the parts and import the bundle

Drive file uploads may be split into parts. The release prompt gives the part
IDs in order, the folder ID, the zip name and the checksum.

1. Add a script file named `Join` (Files + → Script) and paste the join
   function the release prompt gives. It reads the parts in order, writes one
   zip into the named folder, logs the zip's id, and calls
   `importBundle(zipId, checksum)`.
2. Save, choose the join function in the function menu, and Run. If Google asks
   for permission, allow it only if the screen names this project.
3. The log must end with the `Now serving ...` line the release prompt expects
   (version name ending in the first 8 characters of the checksum, the lesson
   count and the file count), then `Previous version kept: ...`. If it says
   `Checksum does not match` or `Nothing was changed`, stop and report the full
   message.
4. Delete the `Join` file (three dots next to it → Delete) and save. Do not
   deploy again. The deployment was versioned in 5.2 before `Join` existed, so
   `Join` is not in it.

After the import, every deployment on the same pointer as the editor's code
serves the new lessons; with the `VERSION_POINTERS` script, a deployment still
on older code does not (§1). Repeat the §4 check for each other deployment. Use
the version numbers and builds you identified, not the page layout, and report
what each shows now, including any that still shows the earlier lessons.

### 5.4 Check the pages (look only)

Open the Schoology deployment's address in a new tab and run every page check
the release prompt lists, plus the daily check in §6. Record each day link as
opened on the right day, yes or no.

### 5.5 Rollback, if the pages are wrong

If the contents page or any lesson page is wrong in a way that would confuse
students:

1. Run the function `rollback` from the editor. Its log says `Now serving ...`
   with the previous version's name. It changes every deployment that runs the
   same pointer as the editor's code (§1); with the `VERSION_POINTERS` script,
   older-code deployments are not changed by it.
2. If 5.2 ran, edit the Schoology deployment back to the version number from
   5.1d.
3. Run `rollback` only once. A second run swaps back to the new version.
4. Report.

### 5.6 Go-live report

In this order:

1. Done, stopped, or rolled back, in one line.
2. Which `Code.gs` version you found in 5.1c.
3. The Schoology deployment's address ending (same as before?) and its old and
   new version numbers.
4. The `Now serving` line, word for word.
5. One line per day link: opened on the right day, yes or no.
6. Whether each named picture check and the SageModeler column passed.
7. Each other deployment: its name, version, id ending, its build from §1 (or
   "unverified"), the pointer it reads, whether it has the save lock (only if
   the build shows it), what its contents page shows, and the one question for
   Katherine if §4 calls for one.
8. Anything that differed from the release prompt.
9. The live-version reading from 5.1g, as its JSON block (§9). If 5.2 ran,
   take a second reading after the new code is saved and add it too.

## 6. Daily check (read only, no yes needed)

Thursday prep now opens the upcoming lesson pages and day links as part of its routine check (Katherine, 2026-12-28: "isn't this preflight?"), so this check runs only when Katherine asks.

Katherine wanted this to run every day (2026-11-22). It runs when she asks or taps, in her UD Chrome, because a scheduled run cannot drive her Chrome. It changes nothing,
so it needs no yes. It never opens the editor's script properties, the data
sheet, the roster sheet or any student record.

1. Open the Schoology deployment's address (§8). If §8 has no address yet, do
   §3 first and report what it found.
2. On the contents page, record each lesson row and its Day links by their
   visible titles. Compare with yesterday's report if you have it: a lesson or
   a Day link that disappeared is a problem; a new one is news, not a problem.
3. Click every Day link, one at a time. For each, confirm:
   - the page opens on that day, not on the lesson's start page;
   - its first screen shows text, with no error message;
   - the pictures on the first screen show, with no broken picture icons or
     bare alt text.
   Go back to the contents page between links.
4. If the contents page has a SageModeler column, confirm each cell shows a
   link or "Coming soon". Click one SageModeler link once to confirm it opens,
   then close that tab.
5. Once a week (Mondays), open Deploy → Manage deployments read only and
   confirm the number of active deployments and each deployment's version
   number match §8 and the last go-live report. A new deployment, or a version
   number that changed, that no one reported is a problem.
6. Type nothing, save nothing, and press no release, mark or flag control.
7. Mondays, with step 5: take a live-version reading (§9) and put its JSON
   block at the end of the daily report.

### Daily report

- If everything passes: one line, for example "Lesson site check: 2 lessons,
  11 Day links, all opened on the right day; no problems."
- If anything fails: the first line says how many problems, then one line each:
  the lesson, the Day link title, and what was wrong (did not open on that day,
  error text, broken picture, missing link). Quote an error message word for
  word.
- Do not include student names, student answers or anything from the data or
  roster sheets.

If a problem would confuse students in class today, say so in the first line.
Do not roll back from a daily check. A rollback needs Katherine's yes.

## 7. Release prompt checklist (for the session that writes one)

A release prompt handed to the Chrome session must contain:

- Katherine's yes for this one release, in her words and with the date.
- The new code file's Drive id, its line count and its marker functions, if
  code changed; and the "known before" versions with their markers.
- The bundle part ids in order, the target folder id, the zip name, the SHA-256
  checksum, and the expected `Now serving` line with lesson and file counts.
- The line printed by `node tools/lesson-host/add-question-details.cjs --check`
  on that exact zip: "Bundle is complete: N lesson(s), each with its question
  list and a page that sends its question details." A prompt without it is not
  sent (2026-12-01; `skills/vt-lesson-site/SKILL.md` §5 check 14).
- The deployment version description.
- The page checks for this release (Day link titles by lesson, named pictures,
  new pages).
- The NEVER list from §2, repeated in full.
- "Expected serving-version check": record the exact version read from the Schoology
  deployment and run `python3 scripts/lesson_host_live_check.py compare --expected-version N`
  with that number. Write no release prompt unless it says MATCH (§9).
- No roster or data sheet ids, no student names, and no school email address.

The 2026-11-22 Cycle 08 and Cycle 09 release prompt is the worked example. It is
kept in Katherine's project files, not in this repo, because it names the roster
sheet's id.

## 8. Known deployments

Fill this in from §3's report. As of 2026-11-25, School Claude found four
active web app deployments, all executing as Katherine:

| Description | Version | Date | Id ends with | Schoology uses it? |
|---|---|---|---|---|
| Biology VT lesson release; verified exploration links; isolated publication retained 2026-11-23 | 9 | Nov 23 | `WumjiG` | yes |
| Untitled | 5 | Nov 23 | `roWNXW` | no |
| Untitled | 2 | Nov 19 | `rXa473` | no |
| Cycle 09 Biology lessons (classroom) | 1 | Nov 18 | `EV-x7B` | no |

On 2026-11-25 Katherine decided, in her words, "the lesson host should only have
one deployment - use only the school account". The three deployments Schoology
does not use were archived that day. One active web app deployment remains:

| Description | Version | Date | Id ends with | Schoology uses it? |
|---|---|---|---|---|
| Biology VT lesson release; verified exploration links; isolated publication retained 2026-11-23 | 9 | Nov 23 | `WumjiG` | yes |

`WumjiG` is the same deployment id this section recorded on 2026-11-21 as
"Biology Lessons Class" version 3; it was renamed and moved to version 9 on
2026-11-23. After the archiving, the contents page loaded and a Cycle 09 Day
link opened on the right day.

Three Biology links point at `WumjiG`, all of the form
`script.google.com/a/macros/redclay.k12.de.us/s/.../exec`:

| Where it sits | Title |
|---|---|
| Biology Academic (0422 2) → Materials, Link | Cell Membrane and Transport Lesson (`?lesson=c09`) |
| Assignment | Cycle 10 · Enzymes_F |
| Assignment | Cycle 11 · The Cell Cycle to Cancer_F |

Checked on 2026-11-25: all 6 Link items, all 9 Pages and all 8 assignments in
the course. No other lesson site address appears in it.

"(classroom)" in the archived third name was only a name: `MODE=classroom` is a
project script property, so it applies to every deployment.

Open point: `WumjiG`'s "Who has access" is **Anyone with Google account**, not
"Anyone within Red Clay Consolidated School District". Left as found; §2 keeps
sharing and access settings out of this skill's hands.

Open point: the project editor titles this project **Lesson Host**, while
`ai-ops/NAMES.md` and §1 call it `biology Lessons Class HTMLs`. Same project id.
Name decisions are recorded in `ai-ops/DECISIONS.md`; until one is recorded there, this is left as found.

## 9. Live-version reading (exact deployed version, read only)

Use this before a go-live, after a deployment change, during the Monday check,
or when a test is meant to represent the live host. The Chrome session uses only
her UD Chrome, signed in to her Red Clay account. No code edits, release, student work, or properties
are part of this reading.

1. Use §3 to identify the exact Schoology-serving deployment from its actual
   link and Manage deployments. Record its current numeric version. If it is
   ambiguous, stop. The saved editor HEAD does not prove what Schoology serves.
2. Obtain a read-only exact source snapshot of **that numbered deployed
   version**, not HEAD. If the approved school tool cannot export or show the
   exact immutable version source, report NO READING. Do not infer a match from
   file names, line counts, markers or the editor's current contents.
3. Fingerprint each compared source file with
   `python3 scripts/lesson_host_live_check.py fingerprint PATH` and the
   markers for that file in `lesson-site-backups/LIVE-BACKUP.json`. The
   SHA-256 must come from the exact deployed version, never from the repository
   backup or from an editor summary. Leave student records and identifiers out.
4. Save a sanitized JSON receipt with `kind: "lesson_host_live_reading"`,
   timezone-aware `captured_at`, `source: "Schoology-serving Apps Script deployed version snapshot"`,
   integer `deployment_version`, and `files` mapping names to the fingerprints.
   Keep any existing private identifiers or raw source in authorized school
   storage. Record the serving version again immediately before relying on a receipt.
5. Run `python3 scripts/lesson_host_live_check.py compare --expected-version N`,
   using that newly observed serving version. For the fictional weekly runner,
   pass the same observed value with `--expected-version N`.

| Verdict | What happens |
|---|---|
| MATCH | The compared backup files match the observed deployed version. Sandbox tests may use it. This does not prove production saves or a later deployment state. |
| DIFFERENT | Stop. Refresh the backup from the exact deployed snapshot, with existing storage authorization, and rerun the check. |
| NO READING | Stop if the snapshot, digest, version, or current version readback is missing, stale, or invalid. Editor HEAD alone stays unverified. |

After any actual release, independently reopen the authorized Schoology-facing
link and complete the existing production checks. A backup test is never a live
submission receipt.
