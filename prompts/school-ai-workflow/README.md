# School AI workflow prompts, 2026-27

**2026-12-10:** School Claude is paused. The Loop 2 worker is UD Chrome: Claude in Chrome in
Katherine's UD Chrome profile on her work computer, signed in to Red Clay Schoology and Drive (see
[`schedule/executors/school-claude.md`](https://github.com/kvond/ai-operations/blob/main/schedule/executors/school-claude.md)).
The retired prompts below still name School Claude. They are history; do not run them.

These are the eight prompts the School AI Workflow Plan 2026-27 marked "Not in GitHub yet". Each
file says who the prompt goes to, when it runs, what it waits on, and the limits the plan sets for
it, with the prompt itself in a box to paste. The plan itself stays private.

Nothing here is installed, scheduled or turned on. A prompt in GitHub is not a running job: each
account's owner saves a prompt in that account only after its pilot passes, and the saved copy in
that account is what actually runs.

| Setup row | Prompt | Goes to | When |
|---|---|---|---|
| 1 | [Pilot 1: Schoology CSV preview in one Biology section](01-pilot-1-schoology-preview.md) | Retired 2026-12-03 | History only |
| 3 | [Pilot 2: a small authorized upload with readback](03-pilot-2-small-upload-readback.md) | Retired 2026-12-03 | History only |
| 4 | [Build or update Biology Schoology assignments from the full lesson](04-biology-schoology-assignments.md) | Retired 2026-12-03 | History only; now schoology-interface §2–§3 |
| 5 | [Pilot 3: scheduled 1:45 p.m. preview](05-pilot-3-scheduled-preview.md) | Retired 2026-12-03 | History only |
| 13 | [Dot's Monday, Wednesday and Thursday overnight runs](13-dot-overnight-runs.md) | Dot | As Dot reports; unverified |
| 16 | [Image set for one VT deck](16-gemini-deck-images.md) | School Gemini | When a deck job needs images |
| 17 | [Video notes with a timestamp for each point](17-gemini-video-notes.md) | School Gemini | When a guide or deck draws on a video |
| 18 | [NotebookLM notebook for one unit](18-gemini-notebooklm-unit.md) | School Gemini | Before the unit's first Teacher Guide |
| 19 | [One 100-point assignment per lesson, all classes](19-cycle-10-one-assignment.md) | Claude extension in the Chrome signed in to Red Clay Schoology | Once, when Katherine pastes it (Dec 16, 2026) |
| — | [Schoology: Import CSV](schoology-import-csv.md) (drafted December 1, 2026) | Retired 2026-12-03 | History only; now the morning Chrome run, [schoology-interface §6](../../skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) |

Limits every prompt keeps:

- One writer per live destination per batch. The only Schoology writer is the morning Chrome run,
  for now UD Chrome on Katherine's work computer, signed in to Red Clay Schoology (Katherine,
  2026-12-10). It replaces School Claude in her Red Clay Chrome (Katherine, 2026-12-07; this replaces her
  2026-12-03 rule naming Claude Duet), which is paused. Agenda writing follows the [schoology-interface](../../skills/schoology-interface/SKILL.md) skill. No AI writes to Infinite Campus, which fills from the Schoology sync.
  If the writer is blocked, the batch waits; no second writer starts.
- Student and family records stay in approved school tools, never in Slack, GitHub or personal AI
  accounts. Reports use batch row numbers, never student names.
- School Gemini hands back files only and writes to no live system.
- No API key, password or Slack link goes in any prompt or file.
