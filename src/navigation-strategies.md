# Navigating this content: five strategies and one multiplexer

*Revised after reading the Herdr and Pi documentation. Where this document contradicts its first version, the documentation won — the corrections are marked **[corrected]** with the source.*

**Sources.** Herdr: [concepts](https://herdr.dev/tui/docs/concepts/), [agents](https://herdr.dev/tui/docs/agents/), [agent automation](https://herdr.dev/tui/docs/agent-automation/), [session state](https://herdr.dev/tui/docs/session-state/), [agent guide](https://herdr.dev/agent-guide.md). Pi: [skills](https://docs.pi.dev/latest/skills), [sessions and context](https://docs.pi.dev/latest/sessions), [README](https://pi.dev).

---

## 0. The three audiences

| The job | Who | What it needs at 04:30 | What it must never do |
|---|---|---|---|
| **The book** | a reader who will never run a session | the narrative, the six areas, the dated schedules, browsable and searchable | leak the operating surface, or grow a build step nobody understands |
| **The desk** | me, with one topic and one gate | the day's row, the drill workspace, the gate, the ledger — one gesture apart | make me scroll 7,000 words to find today |
| **The agents** | `pi` inside a Herdr pane | the same files, scoped to one task | require a browser, a click, or my memory |

Today all three read the same two files, and the schedules exist twice. **Duplication is the disease; the multiplexer question is second, and easier once the first is settled.**

---

## 1. What mdBook actually allows

Tested on this machine, not remembered.

| Fact | Result |
|---|---|
| Chapters must resolve **inside** the source directory | a summary pointing at `../README.md` is **accepted, exits 0, and silently builds a book with no first chapter** |
| `\{{#include ../file.md}}` from **outside** the source directory | **works**, including line ranges (`:1:3`) |
| A file **symlink** inside `src/` | works |
| A **directory** symlink inside `src/` | works |
| `src = "."` to make the repo root the source | copies `.git`, `book/` and `lyrics/` into the output — **337 MB of book** |
| Two books from one tree | no `--config` flag; a second book means **a second directory** with its own `book.toml` and `SUMMARY.md` |
| Preprocessors | arbitrary third-party or in-house, declared in `book.toml` |

**The line worth memorising:** *mdBook can read outside its source directory, but it cannot be told about it.* Include and symlink are the two doors. Everything else is a copy.

---

## 2. Five navigational strategies

### A. One book, one map, sections inside it *(what exists now)*

- **Fixes:** nothing to build, nothing to maintain.
- **Breaks:** at 9,000 words it is a document pretending to be a site.
- **Cost:** zero. **Risk:** the schedules are already duplicated in `README.md`.

### B. Fragments: one source, many views

Move each day's 52 rows to `data/mon.md` … and have every view **include** them:

```markdown
## Monday — economics, auctions, markets

\{{#include ../data/mon.md}}
```

- **Fixes:** the duplication, completely. One table, six views: public book, ops book, day page, README, and the pane's own header.
- **Breaks:** edit-through-preview; the table is no longer where you read it.
- **Cost:** an afternoon for all six. **Fits if** duplication is your sharpest annoyance — it is the only option that kills duplication with no new build target.

### C. Two books from one tree

`book.toml` + `src/SUMMARY.md` for the **public** book; `book-ops/` with its own `book.toml` and summary whose chapters symlink or include the same content, for the **operating** book. Only one is published.

- **Fixes:** audience separation without content separation. The ops book can carry the ledger, the gates, the refusals, the cost tables, and the language the reader-facing book should not.
- **Breaks:** two summaries to keep honest, a CI rule that says which is public.
- **Cost:** three hours. **Fits if** someone other than you should read this without seeing the machine room.

### D. Seven books, one per day, plus a hub

- **Fixes:** the psychological weight of a 52-row table.
- **Breaks:** global search, the cross-day connection between the six, and six deploys.
- **Verdict:** **fails.** The six days are supposed to feed each other; separate sites make that a hyperlink.

### E. The book is a view; the work surface is the panes

Schedules and ledger live in plain files; mdBook reads them through includes and emits a **read-only report**, rebuilt weekly. The doer never opens a browser; the agents never open a browser.

- **Fixes:** the honest split between publishing and working.
- **Breaks:** if you enjoy reading your own site, it takes that away.
- **Cost:** nearly zero — it is B with a clearer story about who the book is for.

| | Duplication | Reader UX | Doer UX | Agent UX | Build cost | Verdict |
|---|---|---|---|---|---|---|
| **A** one book | **worst** | poor at 9k words | poor | fine | none | already failing |
| **B** fragments | **none** | good | good | **best** | low | strong |
| **C** two books | none | **best** | **best** | good | medium | strong |
| **D** seven books | some | per-day fine | good | poor | high | fails the connection test |
| **E** book as view | none | fine | **best** | **best** | none | strongest, if you stop reading yourself |

**B and C are not rivals.** B is how the content stops being duplicated; C is how the two audiences stop reading each other's mail.

---

## 3. The multiplexer, in Herdr's vocabulary

**[corrected]** I wrote "nine plexes" as if a pane were a top-level thing. Herdr's primitives nest, and the nesting is the answer:

| Herdr object | What it is | What it means here |
|---|---|---|
| **Session** | a persistent server namespace (`herdr`, or `herdr session attach work`) | the default session. One is enough; named sessions are for a genuinely separate runtime |
| **Workspace** | the project container; the sidebar rolls agent state up per workspace | **one workspace for this repository** |
| **Tab** | a layout inside a workspace, for views like `agents`, `logs`, `server`, `review` | **a tab per day**: `main`, `mon` … `sat`, `ops`, `inbox` |
| **Pane** | a real terminal, splittable right or down, addressable as `w1:p2` | the three or four jobs inside a day's tab |
| **Agent** | a process Herdr recognises inside a pane — `working`, `blocked`, `done`, `idle`, `unknown` | the `pi` session doing that day's work |

**[corrected]** The count is not "seven plexes": it is **one workspace, nine tabs, about thirty panes**, and the workspace sidebar — which goes `blocked` when any agent is blocked — is the attention router. Nobody counts panes; you look at the sidebar and go where the state says.

| Tab | Panes | What each owns | State on disk |
|---|---|---|---|
| **main** | 4 | the week's calendar · the ledger · the open gates · the conductor agent | `week.md`, `ledger.md` |
| **mon** … **fri** | 3–4 each | the day's schedule · the drill workspace (shell) · the gate (verifier) · the log writer | `days/mon/`, `data/mon.md` |
| **sat** | 4 | the OS and its updates · the interface audit · the compute and its prices · the agent | `days/sat/`, `data/sat.md` |
| **ops** | 3 | the book build · the deploy · the link check | `book/`, CI |
| **inbox** | 2 | the hopper · captured junk awaiting a day | `inbox/` |

### What the documentation changes about the rules

**[corrected]** I said "jump keys are the navigation, not the mouse." **Herdr is mouse-first by design**, and the docs say to teach mouse before keyboard: click panes and tabs, drag split borders, right-click for menus. Keyboard is an optional layer — prefix `ctrl+b`, `prefix+?` for every live binding, `navigate` mode for workspaces. **So my rule becomes: the mouse is the navigation; the keyboard is the reflex for the three or four moves you repeat.**

| The rule I wrote | What the docs actually require |
|---|---|
| "One plex visible at a time" | one **workspace** at a time is fine; inside it, the **sidebar state** decides which tab you open — not a memorised key |
| "Panes write files; sessions carry no state" | **[half corrected]** processes survive detach, layout survives a server restart, and with the Pi integration (`--kind pi`, integration ≥ 2) the **agent conversation resumes too** via `pi --session <id>`. What does **not** survive without `[experimental] pane_history = true` is scrollback — and that flag is off by default because pane history can contain secrets. **So: files carry the gate; the agent session carries the conversation; scrollback carries nothing you may rely on** |
| "Agents tick, they do not poll" | still right, and the docs give the mechanism: `agent prompt --wait` blocks until a settled state (`idle`, `done`, `blocked`), so a conductor can wait on an event instead of polling six panes |
| "One agent per day" | right, and it earns more than parallelism: `herdr agent attach <name>` drops you straight into that day's agent, and `herdr agent read` gets its output without stealing focus |

### The commands, concretely

Layout first, agent second — **`agent start` never creates or splits a pane**, and every create command returns JSON you should parse rather than predict:

```bash
ws=$(herdr workspace create --cwd ~/Work/GitHub/meloncave.github.io --label meloncave --no-focus)
root=$(printf '%s\n' "$ws" | jq -r '.result.root_pane.pane_id')

tab=$(herdr tab create --workspace "$root" --label mon --no-focus)   # a tab per day
pane=$(printf '%s\n' "$tab" | jq -r '.result.root_pane.pane_id')

herdr agent start mon-desk --kind pi --pane "$pane"
herdr agent prompt mon-desk "Read data/mon.md, do week 12's row, write days/mon/w12.md, stop at the gate." \
  --wait --timeout 120000
herdr agent read mon-desk --source recent-unwrapped --lines 80
```

Three status traps the docs are explicit about, and they land exactly on the method:

1. **`done` is not "done when".** `done` means the agent finished and you have not looked at it. `idle` means finished and seen. **Neither means the gate passed.** The gate is a file, and the file is the only thing that decides a week.
2. **`blocked` is not a decision.** It means Herdr recognised an approval or question UI. Detection is deliberately strict, and the docs warn that a novel prompt can show as `idle` — *"idle status is not authorization to approve an action."* **The pane that may buy, publish or deploy is the pane with a human in it.**
3. **`pane wait-output` is not `agent wait`.** Waiting for text is for tests and servers; waiting for lifecycle is for agents. Confusing them is how a conductor concludes "done" because a string matched.

**One more thing the docs hand you almost for free: worktrees as workspace boundaries.** `herdr worktree create --cwd … --branch day/mon --label "Monday variant"` opens a branch as its own workspace, grouped with the parent. **That is your "two different paths" ambition with no new machinery:** a second reading of Monday's schedule is a branch, and a branch is a workspace you can flip between.

---

## 4. The Pi side: navigation is a slash command, not a menu

**[corrected]** My draft treated the agent as a reader of files. Pi has its own navigation surfaces, and they are better than any table of contents:

| Surface | Where it lives | What it buys here |
|---|---|---|
| **Skills** | `SKILL.md`, discovered in `~/.pi/agent/skills/`, `.agents/skills/`, or a project's | one skill per day — `/skill:mon` loads Monday's discipline, its verify command, and its refusals, and nothing else is in context |
| **Prompt templates** | `~/.pi/agent/prompts/*.md` → `/name` | **`/mon`, `/tue`, … `/sat` as the top-level navigation.** Typing `/wed` is the fastest interface to a discipline that exists |
| **`AGENTS.md`** | global, then parent directories, then `cwd` | a per-day `AGENTS.md` inside `days/wed/` scopes constraints, done-when and do-not-touch for that day only |
| **Sessions** | JSONL trees; `--name`, `--continue`, `--resume`, `/tree`, `/fork`, `/clone` | one named session per day-week (`--name wed-w12`), resumable, branchable when a drill forks into two attempts |

**The philosophical fact that settles the topology:** Pi deliberately ships **no sub-agents, no background bash, no plan mode, no built-in to-dos** — the README says to use tmux for background work and a `TODO.md` for todos. **Herdr is that tmux, with agent state on top.** So the six-pane topology is not an embellishment of Pi; it is the shape Pi is designed to be driven in.

**Two rules that follow:**

- **The day's discipline is a skill, not a conversation.** Prose briefs live in `README.md` and the book; the agent gets a skill with a checklist and a verify command, because a skill loads on demand and a pasted brief loads every time.
- **A day's work forks as a session, not a folder.** `/fork` before a variant, `/tree` to compare two attempts; the winner becomes the row in `data/mon.md`. That is branch-parallel work with no new tooling.

---

## 5. The Pythonic part: one environment per day

| Env | Installs | Why separate |
|---|---|---|
| `env/base` | python, uv, ruff, pytest, pandas | shared; everything layers on it |
| `env/mon` | auction maths, option pricing, ledger parsing | nothing numerical Wednesday needs |
| `env/tue` | geometry kernels, SMT bindings, MLIP clients | the heavy one; pin and lock it |
| `env/wed` | soil statistics, GIS, raster tools | geospatial deps break everything they touch |
| `env/thu` | simulation clients, serial tooling | likely wants its own machine, not its own venv |
| `env/fri` | **nothing** — markdown and a photo folder | the joke is that Friday has no software |
| `env/sat` | mdbook, ledger tooling, diff skills | the only env allowed to write `book/` |

```bash
uv run --project env/mon make drill    # the day's drill
uv run --project env/mon make gate     # the day's test
uv run --project env/mon make log      # the day's line
```

**The rule that keeps six environments from becoming six snowflakes:** the agent calls `make`, never a chat message, and the three verbs are identical on all six days. A day that needs a fourth verb has a broken schedule, not a missing script. `requirements.txt` per day is enough if you never solve a dependency by hand; `pyproject.toml` plus a lock is right if these must reproduce in 2028.

---

## 6. Three experiments, cheap, in order

| # | Experiment | Cost | What it settles |
|---|---|---|---|
| 1 | **Fragment one day.** Move Monday's 52 rows to `data/mon.md`, include it in both the README and the Manifesto, build. | 2 hours | whether includes feel like one source of truth or like editing through a letterbox |
| 2 | **One workspace, nine tabs.** `workspace create`, then a tab per day with three panes; capture every ID from JSON; do **not** start agents yet. | 3 hours | whether the tab-per-day topology is legible in the sidebar, and whether you can find the blocked tab |
| 3 | **One real week with two live day-tabs**, Monday and Saturday, one `pi` agent each, `agent prompt --wait`. Log every jump, every wait, and every piece of state you lose. | 1 week | the real pane count. My guess: four of the six days never need a live agent daily, only a live file |

**Do them in that order.** Experiment 1 removes the duplication regardless of what you decide about the rest, and it is cheap enough to start tonight.

---

## 7. What I would do

**B, then E, then C if the machine room needs a door.** Fragments first, because duplication is the only failure on that list that compounds daily. Book-as-view second. Two books third, and only when there is a reader who should not see the ledger.

**One workspace, nine tabs — not nine workspaces, and not seven "plexes."** The sidebar is the only navigation that scales, and it only aggregates per workspace. Nine workspaces means nine sidebars to check by hand.

**Pi sessions named by day-week, skills named by day, prompt templates named by day.** `/mon` should be the fastest interface to Monday that exists, and `--name mon-w12` should be the thing that comes back after a reboot.

---

## 8. Questions only you can answer

1. **Is the public book the whole method, or the shelf?** If it is the shelf, C is required. If it is the method, C is a door nobody walks through.
2. **Does a day's schedule need to be readable while the day is running?** If yes, the day-tab is real. If no, the schedule is a Saturday artifact and the tab is three panes of ceremony.
3. **Which day gets its own machine?** Thursday almost certainly — and maybe Wednesday, if the geospatial stack is as hostile as it usually is.
4. **Ledger in git, or in a database?** Git is diffable and free; a database is queryable and becomes a second system. My vote: git until a query is impossible without it.
5. **Do you want pane history on?** It restores scrollback after a server restart and it stores every secret that ever scrolled past. Default is off, and the docs are right to default it off.
6. **Does the ops tab ever touch anything destructive?** Herdr will happily run `herdr server stop`, close panes, and hand a `blocked` prompt to whichever agent is looking. The approval belongs to the pane with a human in it — the docs say so, and so should the schedule.
