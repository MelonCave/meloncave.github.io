# Navigating this content: five strategies and one multiplexer

*A brainstorm, not a decision. Every option below is written so that it can be refused with a reason rather than argued with.*

**The problem, stated plainly.** One body of content now has three audiences, and only one of them is a reader:

| The job | Who | What it needs at 04:30 | What it must never do |
|---|---|---|---|
| **The book** | a reader who will never run a session | the narrative, the six areas, the dated schedules, browsable and searchable | leak the operating surface, or grow a build step nobody understands |
| **The desk** | me, with one topic and one gate | the day's row, the drill workspace, the gate, the ledger — one keystroke apart | make me scroll a 7,000-word document to find today |
| **The agents** | `pi.dev` in `herdr` | the same files, in a pane, scoped to one task | require a browser, or a click, or my memory |

Today all three read the same two files, `README.md` and `src/Manifesto.md`, which now contain the same schedules twice. **Duplication is the disease.** The multiplexer question — six more plexes, or seven, or nine — is the second question, and it is easier once the first is settled.

---

## 1. What mdBook actually allows

Tested on this machine today, not remembered. This is the whole design space, and it is smaller than it looks.

| Fact | Result |
|---|---|
| Chapters must resolve **inside** the source directory | a summary pointing at `../README.md` is **accepted, exits 0, and silently builds a book with no first chapter** |
| `{{#include ../file.md}}` from **outside** the source directory | **works**, including line ranges (`:1:3`) and anchors |
| A file **symlink** inside `src/` | works |
| A **directory** symlink inside `src/` | works |
| `src = "."` to make the repo root the source | copies `.git`, `book/` and `lyrics/` into the output — **337 MB of book** |
| Two books from one tree | no `--config` flag; a second book means **a second directory** with its own `book.toml` and `SUMMARY.md` |
| Preprocessors | arbitrary third-party or in-house, declared in `book.toml` |

**The one line worth memorising:** *mdBook can read outside its source directory, but it cannot be told about it.* Include and symlink are the two doors. Everything else is a copy.

---

## 2. Five navigational strategies

### A. One book, one map, sections inside it *(what exists now)*

Everything in `Manifesto.md`; one `SUMMARY.md`; the reader scrolls or uses search.

- **Fixes:** nothing to build, nothing to maintain.
- **Breaks:** at 9,000 words it is a document pretending to be a site. Navigation is the browser's find bar.
- **Cost:** zero. **Risk:** the schedules are already duplicated in `README.md`.

### B. Fragments: one source, many views

Move each day's 52 rows to `data/mon.md`, `data/tue.md`, … and have every view **include** them:

```markdown
## Monday — economics, auctions, markets

{{#include ../data/mon.md}}
```

- **Fixes:** the duplication, completely. One table, six views: the public book, the ops book, the day's ops page, the README, the weekday pane's header.
- **Breaks:** edit-through-preview, because the table is no longer where you see it. Diff noise is small but the *browsing* model is not.
- **Cost:** an afternoon for all six. **Fits if** the duplication is the thing that annoys you most. It is the only option that fixes duplication without adding a build target.

### C. Two books from one tree

`book.toml` + `src/SUMMARY.md` for the **public** book; `book-ops/book.toml` + `book-ops/SUMMARY.md` for the **operating** book, whose chapters are includes and symlinks into the same content. Both build in CI; only one is published.

- **Fixes:** audience separation without content separation. The ops book can carry the ledger, the gates, the refusals, the cost tables and the profanity that the reader-facing book should not.
- **Breaks:** two summaries to keep honest; a CI job that publishes only one; a rule that says which directory is public.
- **Cost:** three hours, and it doubles the build. **Fits if** you want a reader who is not you to be able to read this without seeing the machine room.

### D. Seven books, one per day, plus a hub

`book-mon/`, `book-tue/`, … each with its own source, built and deployed side by side; the hub links out.

- **Fixes:** the psychological problem of a 52-row table — each day becomes a small, complete, dated thing a man can hold.
- **Breaks:** everything else. Six summaries, six deploys, no global search, and cross-day connections (Saturday's whole job) become hyperlinks between sites.
- **Cost:** a day of setup and a permanent maintenance tax. **Fails** on the one thing that matters here: the six days are supposed to feed each other.

### E. The book is a view; the work surface is the panes

The schedules and the ledger live in plain files. mdBook reads them through includes and produces a **read-only report**, regenerated weekly. The doer never opens a browser; the agents never open a browser; the book exists for the reader and for the archive.

- **Fixes:** the honest separation of "publishing" from "working". Nobody edits a book to do a day's work.
- **Breaks:** if you actually enjoy reading your own site, this takes it away.
- **Cost:** nearly zero — it is B with a clearer story about who the book is for.

### The comparison

| | Duplication | Reader UX | Doer UX | Agent UX | Build cost | Verdict |
|---|---|---|---|---|---|---|
| **A** one book | **worst** | poor at 9k words | poor | fine | none | status quo, already failing |
| **B** fragments | **none** | good | good | **best** — one file per day | low | strong |
| **C** two books | none beyond B | **best** | **best** | good | medium | strong |
| **D** seven books | some | good per day | good | poor | high | fails the connection test |
| **E** book as view | none | fine | **best** | **best** | none | strongest, if you stop reading yourself |

**B and C are not rivals.** B is how the content stops being duplicated; C is how the two audiences stop reading each other's mail. Do B first, then C if the machine room needs a door.

---

## 3. The multiplexer: main, six, and the two you did not count

You suspect six more plexes plus a main one. **I think it is seven or nine, and that the count is the wrong question** — the right question is what each plex owns on disk, because a pane that owns nothing is a window you will close.

| Plex | Panes | What each pane owns | State on disk |
|---|---|---|---|
| **main** | 4 | the week's calendar · the ledger · the open gates · the conductor agent | `week.md`, `ledger.md` |
| **mon** | 4 | the day's schedule · the drill workspace · the gate · the log writer | `days/mon/`, `data/mon.md` |
| **tue … fri** | 4 each | the same four, with a different workspace root | `days/tue/` … |
| **sat** | 4 | the week's artifacts · the refactor diff · the compaction targets · the agent | `weeks/2027-Wnn/` |
| **ops** *(the eighth)* | 3 | the book's build · the deploy · the link check | `book/`, CI |
| **inbox** *(the ninth)* | 2 | the hopper · captured junk awaiting a day | `inbox/` |

**Seven plexes × four panes is twenty-eight windows.** That is not a workspace, that is a haystack. Three rules make it survivable:

1. **One plex visible at a time.** The physical screen shows one day; herdr's jump keys are the navigation, not the mouse. If a plex cannot be reached in one keystroke, it does not exist.
2. **Panes write files; sessions do not carry state.** Everything that survives a reboot is a file named by ISO date. A pane that remembers something in scrollback is a pane that will lie to me on Monday.
3. **Agents tick, they do not poll.** Six background agents polling is a tokenspend leak wearing a productivity costume. The conductor wakes a day's agent with a task; nothing else runs idle.

**The two you did not count, and why they earn their place:** the **ops** plex is the only thing that keeps the published book from being hand-built, and the **inbox** plex is where the hopper lives — the object the whole method is built to keep loaded. Skip them and the six day-plexes become six places to put off decisions.

---

## 4. The Pythonic part: one environment per day

The reason to want separate environments is the same as the reason to want separate panes: **each day has different tools and none of them should be able to break the others.** Six environments also means six dependency trees, which is six chances for `torch` to eat a terabyte.

| Env | Installs | Why it is separate |
|---|---|---|
| `env/base` | python, uv, ruff, pytest, pandas | shared; everything else layers on it |
| `env/mon` | auction maths, option pricing, ledger parsing | nothing numerical that Wednesday needs |
| `env/tue` | geometry kernels, SMT bindings, MLIP clients | the heavy one; pin it and lock it |
| `env/wed` | soil statistics, GIS, raster tools | geospatial deps that break everything they touch |
| `env/thu` | simulation clients, serial/telemetry tooling | likely needs its own machine, not its own venv |
| `env/fri` | **nothing** — markdown and a photo folder | the joke is that Friday has no software |
| `env/sat` | mdbook, ledger tooling, diff skills | the only env allowed to write `book/` |

**Mechanics, if you want them:** `uv` with a `pyproject.toml` and a lockfile per day, a shared `env/base` as the source of truth for versions, and one command per day:

```bash
uv run --project env/mon make drill    # the day's drill
uv run --project env/mon make gate     # the day's test
uv run --project env/mon make log      # write the day's line
```

**The rule that keeps it Pythonic rather than six snowflakes:** the agent calls `make`, never a chat message. `make drill`, `make gate`, `make log` are the same three verbs for all six days, and a day that needs a fourth verb has a broken schedule, not a missing script. `requirements.txt` per day is enough if you never want to solve a dependency by hand; `pyproject.toml` plus a lock is right if the environments must be reproducible in 2028.

---

## 5. Three experiments worth running before any of this is chosen

| # | Experiment | Cost | What it settles |
|---|---|---|---|
| 1 | **Fragment one day.** Move Monday's 52 rows to `data/mon.md`, include it in both the README and the Manifesto, build. | 2 hours | whether includes feel like a single source of truth or like editing through a letterbox |
| 2 | **Build two books.** `book-ops/` with its own `book.toml` and a summary that symlinks the same chapters; publish only the public one. | 3 hours | whether the machine room needs its own door |
| 3 | **Run three plexes, not seven.** main, Monday, Saturday — one week, and log every jump and every piece of state you lose. | 1 week | the real pane count. My guess is that four of the six days do not need a live plex daily, only a live *file* |

**Do them in that order.** Experiment 1 removes the duplication regardless of what you decide about the rest, and it is cheap enough to start tonight.

---

## 6. What I would do, if you want the opinion you asked for by asking

**B, then E, then C if the machine room needs a door.** Fragments first, because duplication is the only failure on that list that compounds daily. Book-as-view second, because a published report should never be the place where work happens. Two books third, and only when you have a reader who should not see the ledger.

**Three plexes for a week before seven.** The pane count is a hypothesis about attention, and attention is the one resource this whole repository is built to spend carefully. If a day's plex is never opened on its day, that day's surface is a file and an agent, not a window.

---

## 7. Questions only you can answer

1. **Is the public book the whole method, or the shelf?** If it is the shelf, C is required. If it is the method, C is a door nobody walks through.
2. **Does a day's schedule need to be readable while the day is running?** If yes, the day-plex is a real window. If no, the schedule is a Saturday artifact and the plex is three panes of ceremony.
3. **Which day gets its own machine?** Thursday, almost certainly — and maybe Wednesday, if the geospatial stack is as hostile as it usually is.
4. **Ledger in git, or in a database?** Git is diffable and free; a database is queryable and becomes a second system to maintain. My vote is git until a query is impossible without it.
5. **Is herdr's persistence a resume or a state machine?** If restoring a layout restores *where I was*, it is a state machine and it needs the same discipline as the ledger. If it only restores *what was open*, it is a convenience and can be broken without consequence.
