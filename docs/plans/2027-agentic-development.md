# The 2027 agentic development plan

*Written 2026-12-13, about this repository, in this repository. It implements the three experiments in `docs/navigation-strategies.md`, in the order that document demands. Week 1 is Monday **2027-01-04**; every date below is that year's calendar, not a sprint number. Every gate is a command whose output can be wrong.*

**The disease, and the order of treatment.** The six schedules exist twice: 312 dated rows in `README.md` and the same 312 in `src/Manifesto.md`. Duplication compounds daily; the multiplexer question does not, and it is easier once the duplication is gone. So: kill the duplication first, build the topology second, put one agent in it third, and decide nothing about a second book until the third phase has produced numbers.

**Friction, not fences.** Nothing here forbids a shortcut. The dated gate is the ceremony, and every step is reversible in one command. Step 1.1 is short enough to run tonight; its gate date stays 2027-01-04 because a gate that can be moved is not a gate.

## The baseline, measured on 2026-12-13

| What | Where | The number today |
|---|---|---|
| Schedules duplicated | `README.md` and `src/Manifesto.md` | 312 rows each, 6 tables each |
| Table headers | same two files | 6 `Done when` lines each |
| Dates carried in rows | same two files | 312 each, 2027-01-04 → 2028-01-01 |
| Words the reader must scan | same two files | 7,305 and 9,000 |
| Include lines | both files | 0 |
| `data/` directory | repo root | does not exist |
| herdr layout | anywhere | does not exist |
| Per-day pi surfaces | `~/.pi/agent` | does not exist |
| Work owed | the year | 312 sessions |

**Not in scope.** This plan is not the year's content — the 312 rows are already written. It is not a rewrite of the voice, and not an edit to any tracked file: it is a dated sequence of changes, with the test that proves each one happened. The `env/<day>` environments from `docs/navigation-strategies.md` §5 are also out of scope for January; each day's `Makefile` lands with its first real drill.

## The calendar, with the gates

| Block | Dates | What it settles | Cost | The gate |
|---|---|---|---|---|
| **1 · Fragments** | Mon 2027-01-04 → Sat 2027-01-09 | whether one source of truth beats editing where you read | 2 hours | **2027-01-09**: 312 rows in `data/`, 0 in the views, dates identical to `HEAD` |
| **2 · One workspace, nine tabs** | Mon 2027-01-11 → Sat 2027-01-16 | whether tab-per-day is legible, and how fast the blocked tab is found | 3 hours | **2027-01-16**: 9 tabs and 28 panes counted from JSON, blocked tab found in under 10 seconds |
| **3 · One real week, two live day-tabs** | Mon 2027-01-18 → Sat 2027-01-23 | the real pane count, and how many days need a live agent | 1 week, 30 minutes a day | **2027-01-23**: `ops/exp3.md` carries four numbers and a jump log |
| **Decision, not a phase** | Mon 2027-01-25 → Sat 2027-01-30 | B+E or C, and whether anything is built after this month | 1 hour | **2027-01-30**: `ops/decision.md`, one paragraph, dated |

**The five rules this plan inherits, and what each forbids.**

| Rule | What it forbids |
|---|---|
| **Layout before agents** | `herdr agent start` never creates, splits or moves a pane; an agent is started into a terminal that already exists |
| **IDs are parsed, never predicted** | no literal `w1:p2` in a script; every id comes from `.result.*` of the command that made it |
| **The gate is a file** | `done` means the agent finished, not that the week passed; the file in `days/` and the number in `ops/` decide |
| **The mouse is the navigation** | no memorised jump table; the sidebar's blocked state is the router, and the keyboard is the reflex for three or four moves |
| **One workspace, nine tabs** | not nine workspaces; the sidebar only rolls state up per workspace |

---

## Phase 1 · Fragments — Mon 2027-01-04 → Sat 2027-01-09

**The shape.** `data/mon.md` … `data/sat.md` each hold one complete table: header, separator, 52 rows, nothing else. Every view keeps its own heading and gains one include line. Each view keeps the sentence it already has for that day, so the reader loses nothing and the writer gains one place to edit.

```markdown
## Monday — economics, auctions, markets, and caving in the centralizers

{{#include ../data/mon.md}}
```

From `README.md` at the repo root the line is `{{#include data/mon.md}}`. mdBook reads outside its source directory through includes; that is the door, and there is no second door.

| Step | What changes on disk | The command | Done when | Rollback |
|---|---|---|---|---|
| **1.1** Mon 2027-01-04 | `data/mon.md` new, 54 lines: header, separator, 52 rows. `src/Manifesto.md` loses those 54 lines and gains one include line | `mkdir -p data` then `git show HEAD:src/Manifesto.md > /tmp/herdr/old-manifesto.md`, then cut the Monday table twice — once to `/tmp/herdr/old-mon.md`, once to `data/mon.md` — identically | `grep -c 20[0-9][0-9]- data/mon.md` is 52 and `diff /tmp/herdr/old-mon.md data/mon.md` prints nothing | `git restore src/Manifesto.md` and `rm data/mon.md` |
| **1.2** Tue 2027-01-05 | `README.md` loses its Monday table, gains `{{#include data/mon.md}}` | `grep -c '#include' README.md` then `grep -c 'Done when' README.md` then `mdbook build --dest-dir /tmp/herdr/book` | 1 include line, 5 tables left in the view, and Monday's 52 dates appear once each in `/tmp/herdr/book/index.html` | `git restore README.md` |
| **1.3** Wed 2027-01-06 · **Gate** | `data/tue.md`, `data/wed.md`; both views include both | `mdbook build --dest-dir /tmp/herdr/book` and count dates in the built HTML | 3 fragments, 156 rows in `data/`, 0 leftovers in either view, 6 include lines across the two views | `git restore README.md src/Manifesto.md` and `rm data/tue.md data/wed.md` |
| **1.4** Thu 2027-01-07 | `data/thu.md`, `data/fri.md`; both views include both | same build, plus `grep -c '#include' README.md src/Manifesto.md` | 5 fragments, 260 rows, 10 include lines | restore the two views, `rm` the two fragments |
| **1.5** Fri 2027-01-08 | `data/sat.md`; both views include it. The last duplicate in the repository is gone | same build | `grep -c 'Done when' README.md src/Manifesto.md` is 0 and 0; `grep -c 20[0-9][0-9]-` is 1 and 2 (the prose dates that were never rows) | `git restore README.md src/Manifesto.md` and `rm data/sat.md` |
| **1.6** Sat 2027-01-09 · **Gate** | nothing new on disk; the proof is the build | `git show HEAD:README.md > /tmp/herdr/old-readme.md` and `git show HEAD:src/Manifesto.md > /tmp/herdr/old-manifesto.md`, then extract every dated row from `data/` to `/tmp/herdr/new-rows.txt` and from each `HEAD` blob to `/tmp/herdr/old-readme-rows.txt` and `/tmp/herdr/old-manifesto-rows.txt`, then `diff` the first against the other two | both diffs print nothing, all three extracts are 312 lines, each of the six week-52 topics (`Publish the 2028 Monday syllabus` and its five siblings) appears exactly once in `/tmp/herdr/book/index.html`, and `git status --porcelain` lists only `data/` and the two views | `git restore README.md src/Manifesto.md` and `rm -r data/` |

**The failure this phase is built to catch:** a row edited in a view instead of its fragment. After 1.5 no view contains a dated table row, so the failure is impossible rather than unlikely, and the 2027-02-27 standing gate checks that it stayed impossible.

---

## Phase 2 · One workspace, nine tabs — Mon 2027-01-11 → Sat 2027-01-16

**The topology, fixed here so the tests can count it.** One workspace labelled `meloncave`; nine tabs: `main`, `mon`, `tue`, `wed`, `thu`, `fri`, `sat`, `ops`, `inbox`; **28 panes**, because the arithmetic has to be stated before it can be wrong.

| Tab | Panes | What each owns | State on disk |
|---|---|---|---|
| `main` | 4 | this week's calendar · the ledger · the open gates · the conductor | `week.md`, `ledger.md` |
| `mon` … `fri` | 3 each | the day's row and schedule · the drill shell · the gate's verifier | `days/<day>/`, `data/<day>.md` |
| `sat` | 4 | the OS and its updates · the interface audit · the compute and its prices · the log writer | `days/sat/`, `data/sat.md` |
| `ops` | 3 | the book build · the deploy · the link check | `book/` (built, never edited) |
| `inbox` | 2 | the hopper · captured junk awaiting a day | `inbox/` |

**Every command below writes its JSON to `/tmp/herdr/` and parses the id from that file.** Predicting an id is how a script works once.

| Step | What changes on disk | The command | Done when | Rollback |
|---|---|---|---|---|
| **2.1** Mon 2027-01-11 | `/tmp/herdr/herdr-api.schema.json`, `version.txt`; no repo change | `mkdir -p /tmp/herdr` then `herdr --version > /tmp/herdr/version.txt` and `herdr api schema --output /tmp/herdr/herdr-api.schema.json` and `herdr integration install pi` then `herdr integration status` | the schema file names `root_pane`, `tab_id` and `pane_id`, and `integration status` lists `pi` as current | `herdr integration uninstall pi` |
| **2.2** Mon 2027-01-11 | nothing in the repo; ids in `/tmp/herdr/ws.json` | `herdr workspace create --cwd ~/Work/GitHub/meloncave.github.io --label meloncave --no-focus > /tmp/herdr/ws.json` then `jq -r '.result.workspace.workspace_id' /tmp/herdr/ws.json` and `jq -r '.result.root_pane.pane_id' /tmp/herdr/ws.json`, then three splits of the `main` root pane: `herdr pane split <main root> --direction right --no-focus` twice and `--direction down` once | both `jq` calls print an id, `herdr workspace get` on that id returns label `meloncave`, and `main` holds 4 panes — the calendar, the ledger, the gates, the conductor | `herdr workspace close <workspace_id>` |
| **2.3** Tue 2027-01-12 | one JSON file per tab and pane under `/tmp/herdr/` | `WS=$(jq -r '.result.workspace.workspace_id' /tmp/herdr/ws.json)` then, per day, `herdr tab create --workspace "$WS" --label mon --no-focus > /tmp/herdr/tab-mon.json`, then `jq -r '.result.root_pane.pane_id' /tmp/herdr/tab-mon.json`, then `herdr pane split <root> --direction right --no-focus` and `--direction down --no-focus` | `herdr tab list --workspace "$WS" > /tmp/herdr/tabs.json` then `grep -c '"tab_id":'` is 7, and `herdr pane list --workspace "$WS" > /tmp/herdr/panes.json` then `grep -c '"pane_id":'` is 22 | `herdr tab close <tab_id>` for each day tab |
| **2.4** Wed 2027-01-13 · **Gate** | `sat` gains its fourth pane; `ops` (3 panes) and `inbox` (2 panes) exist | the same two commands, three more times | `grep -c '"tab_id":' /tmp/herdr/tabs.json` is 9 and `grep -c '"pane_id":' /tmp/herdr/panes.json` is 28, counted from JSON rather than remembered | close the three new tabs |
| **2.5** Thu 2027-01-14 | `scripts/herdr-layout.sh` new and tracked; `~/.local/state/meloncave/ids.env` outside the repo | `bash scripts/herdr-layout.sh` twice | the second run creates nothing: still 1 workspace labelled `meloncave`, 9 tabs, 28 panes, and the script prints the ids it found rather than making new ones | `rm scripts/herdr-layout.sh`; the layout stays, which is the point |
| **2.6** Fri 2027-01-15 | nothing; the test is the restart | `herdr server stop` with nothing running, relaunch `herdr`, then `herdr tab list --workspace "$WS" > /tmp/herdr/tabs2.json` and `grep -c '"tab_id":' /tmp/herdr/tabs2.json` | 9 tabs after the restart. Scrollback is gone because `[experimental] pane_history` is off, and that loss is recorded as expected | re-run `bash scripts/herdr-layout.sh` |
| **2.7** Sat 2027-01-16 · **Gate** | `ops/exp2.md` new | `herdr agent start probe --kind pi --pane "$INBOX_PANE"` then `herdr agent prompt probe "Show me an approval prompt, then wait." --wait --until blocked --timeout 120000` | `ops/exp2.md` carries four things: the pane count from JSON, the seconds to find the blocked tab with the mouse, one sentence on whether the sidebar was legible, and the reason `blocked` is not a decision. Under 10 seconds, or the tab design is wrong | `herdr agent send-keys probe esc` then `herdr pane close <inbox pane>` |

**What this phase refuses to do:** start a single agent before 2.7. A layout with agents already in it cannot be measured, because every pane's state is the agent's, not the layout's.

---

## Phase 3 · One real week, two live day-tabs — Mon 2027-01-18 → Sat 2027-01-23

**Two days live, four days as files.** Monday (week 3: *my informational edges and their half-lives*) and Saturday (week 3: *minutes by surface: shell, browser, agent, editor*) each get a live `pi` agent in their tab. Tuesday to Friday get the same files and no agent. The week's yield is the number of days that turn out to need one.

**The pi surfaces, and where they live.**

| Surface | Path | What it buys |
|---|---|---|
| A skill per day | `~/.pi/agent/skills/day-mon/SKILL.md` … `day-sat` | `/skill:mon` loads Monday's discipline, its verify command and its refusals, and nothing else is in context |
| A prompt template per day | `~/.pi/agent/prompts/mon.md` … `sat.md` | `/mon` … `/sat` as the top-level navigation; the fastest interface to a discipline that exists |
| A per-day `AGENTS.md` | `days/mon/AGENTS.md` … `days/sat/AGENTS.md` | constraints, done-when and do-not-touch for that day only |
| A named day-week session | `pi --name mon-w03` | what comes back after a reboot, and what a variant forks from |

| Step | What changes on disk | The command | Done when | Rollback |
|---|---|---|---|---|
| **3.1** Mon 2027-01-18 | six skill directories under `~/.pi/agent/skills/`, none inside the repo | `pi`, then `/skill:mon` in a fresh session | six files exist, each under 60 lines, each naming one verify command and three refusals; `pi` lists all six | `rm -r ~/.pi/agent/skills/day-mon` … `day-sat` |
| **3.2** Tue 2027-01-19 | six `~/.pi/agent/prompts/<day>.md`; six `days/<day>/AGENTS.md` in the repo | `/mon` … `/sat` typed in `pi`, one after another | all six resolve, and `grep -l 'done when' days/*/AGENTS.md` returns six files, each naming one file to touch and one never to touch | `rm` the six prompts; remove `days/` |
| **3.3** Wed 2027-01-20 · **Gate** | `mon-desk` and `sat-desk` agents running in the `mon` and `sat` tabs; sessions named `mon-w03`, `sat-w03` | `herdr agent start mon-desk --kind pi --pane "$MON_PANE" -- --name mon-w03` then `herdr agent prompt mon-desk "Read data/mon.md, do week 3's row, write days/mon/w03.md, stop at the gate." --wait --timeout 900000` | `herdr agent list > /tmp/herdr/agents.json` shows exactly 2 live agents in the `mon` and `sat` tabs, and after `herdr server stop` plus a restart, `pi --session mon-w03` opens Monday's conversation where it stopped | `herdr agent send-keys mon-desk esc` then close the panes; re-run the layout script |
| **3.4** Thu 2027-01-21 | `days/mon/w03.md` carries two attempts | in `mon-desk`: `/fork` before the variant, then `/tree` to compare, then the winning attempt is written into `data/mon.md`'s week-3 row | two attempts exist in one tree, `days/mon/w03.md` marks one `winner:`, and the losing attempt is still readable | `/tree` back to the fork point; no file to restore |
| **3.5** Fri 2027-01-22 | `ops/w03-jumps.csv` new, one row per jump: time, tab, target, reason, seconds lost, agent | no agent today — the subtraction is the measurement | Friday's row in the log says `agent: none`, Friday's gate still passed, and the log has a row for every jump, including the ones that wasted nothing | nothing; a control has no rollback |
| **3.6** Sat 2027-01-23 · **Gate** | `ops/exp3.md` new | `herdr agent prompt sat-desk "Close the machine's book for this week: count the jumps, the minutes lost, the days that needed an agent and the panes actually used. Write ops/exp3.md." --wait --timeout 900000` | `ops/exp3.md` carries four numbers — jumps, minutes lost, days that needed a live agent, panes actually used — and one sentence naming which days are file-only. Fewer than four numbers means the week is written down as failed | the file is a report; delete it and the week still happened |

**The point of the week.** Four of six days are expected to need no agent at all: a live file and a live verifier, not a live conversation. If Saturday's file says all six days needed an agent, the tabs are right and the cost is real; if it says two, Phase 2 is closed and nothing after it gets built until a day demands it.

---

## Standing gates, after the month is over

| Date | Week | The test | If it fails |
|---|---|---|---|
| **2027-02-27** | W8, Saturday | `grep -c 'Done when' README.md` and `src/Manifesto.md` both return 0; no dated table row lives outside `data/` | a fragment was edited in the view; restore the view and re-cut the fragment from it |
| **2027-07-03** | W26, Saturday | `grep -c '#include' README.md src/Manifesto.md` is 6 and 6, the six fragments still hold 52 rows each, and `git log data/` shows edits since January | the fragments became a letterbox and the year was edited somewhere else; that is the honest verdict, and the fix is one view only, with the other generated |
| **2027-12-11** | W49, Saturday | `data/2028-mon.md` … `data/2028-sat.md` exist, 52 rows each, dated from 2028-01-03 | the forward test failed: the calendar was not written before the year ended |

---

## What would make this fail

| The failure | The symptom on a date | The stop |
|---|---|---|
| **The fragments become a letterbox** — one source of truth that nobody wants to edit through | `git log data/` is empty on 2027-02-27 while the views were edited | one view stays authoritative, the other becomes a generated copy, and the include is kept only where it costs nothing |
| **A row is edited in the view** | `grep -c 'Done when' README.md` returns 1 on 2027-02-27 | the duplicate is back; delete the view's table, not the fragment |
| **Ids are copied out of this document instead of parsed** | any `w1:p` literal inside `scripts/herdr-layout.sh` | the script stops working after one restart; the fix is `.result.*` and `jq`, always |
| **Agents are started before the layout exists** | an agent appears in `main` on 2027-01-20 | `herdr pane move` it to its day tab, then fix the script so it cannot happen twice |
| **`done` is read as "gate passed"** | a week scored with no file in `days/` | the week is scored failed, per the scoreboard; the file is the only thing that decides |
| **Nine tabs of ceremony, three tabs of work** | `ops/exp3.md` says four of six days never opened | close those tabs on 2027-01-30; the day is a file, and a file needs no tab |
| **A second book before there is a reader** | `book-ops/` exists and `ops/decision.md` does not | delete the second book; a build target with no reader is a second mouth to feed |
| **The month becomes the year** | February opens with layout work and no session has been run | the layout is declared finished on 2027-01-23 whether or not it is finished; the 312 rows are the deliverable, the machine is only the carriage |

---

## Open questions

| # | The question | My default until you say otherwise | The date it must be answered | What the answer changes |
|---|---|---|---|---|
| 1 | **Is the public book the whole method, or the shelf?** | the method; the machine room stays out of the published book until a reader exists | **2027-01-30** | whether `book-ops/` is built at all, and whether the ledger is ever published |
| 2 | Does a day's schedule need to be readable while the day is running? | no for Tue, Wed, Thu; yes for Mon and Sat | **2027-01-23** | how many live day-tabs survive the week |
| 3 | Which day gets its own machine? | Thursday, and Wednesday if the geospatial stack is hostile | **2027-01-30** | whether one pane becomes `--machine` instead of a local one |
| 4 | Ledger in git, or in a database? | git, until a query is impossible without a database | **2027-03-27** | a second system, or none |
| 5 | Pane history on? | off; a secret that scrolled past is still a secret | **2027-02-27** | whether scrollback survives a server restart, and what that costs |
| 6 | Which pane may approve, publish, deploy? | the `ops` pane with a human in it; no agent is ever given that pane | **2027-01-16** | the topology of approval, and whether `blocked` can be answered by an agent |

---

## Start here

**Step 1.1 is an evening's work and it removes half the duplication.** Run it any night before **2027-01-04**, then hold the gate on that date: 312 dated rows in `data/`, 312 in each `HEAD` view, two diffs that print nothing.

**The one decision after the month:** on **2027-01-30**, write `ops/decision.md`. It names **B+E** — fragments, and the book as a read-only view rebuilt weekly — or it names **C** and a second `book.toml` with a written trigger for the reader who should not see the ledger. Nothing after January is built until that paragraph exists, because a topology chosen without numbers is a preference with a diagram.

**Free. Self-led. No tool required until a gate says otherwise. To God be the glory.**
