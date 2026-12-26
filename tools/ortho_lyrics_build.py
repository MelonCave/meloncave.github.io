#!/usr/bin/env python3
"""Build the 320 ortho Beat lyrics from _data/entries.txt.

Entry format (one per line, pipe separated):
title | ref | verse text | line / line / ... (9 lines) | refrain | chant1 ; chant2 ; chant3 | gospel response

320 entries = 320 consecutive days from 2026-12-26; axis = index % 10 (ten-day ortho circuit).
"""
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "ortho" / "lyrics" / "_data"
OUT = ROOT / "ortho" / "lyrics"
LIST = ROOT / "lyrics" / "ortho-320-beat-lyrics-2027.md"

AXES = [
    "Jesus Christ — the vertical",
    "Scripture, commentary and the classics — the deep axis",
    "Martial arts — the live axis",
    "Strength — the load axis",
    "Mobility and tai chi — the balance axis",
    "Breathwork — the hinge axis",
    "Strategy (Art of War) — the adversarial axis",
    "Beginner's mind (Daoism/Buddhism as method) — the subtractive axis",
    "The machine (herdr, pi, OpenRouter, open weights, agents) — the multiplexed axis",
    "The new axis (orthogonality) — the flanking axis",
]

STYLES = [
    "sparse Afro-Cuban dub poetry, 68 BPM one-drop, congas, cowbell, muted trombone stabs, pedal steel cry, gospel call-and-response, auctioneer chant, yodel, sparse modal trumpet solo, dub scat, tape echo throws, long gaps, no sung chorus",
    "1950s Beat generation spoken word over western swing dub, 78 BPM, brushed snare shuffle, walking upright bass, twin fiddles, virtuoso pedal steel, gospel choir answers, auctioneer chant, yodel, miles davis blue trumpet notes, tape echo, no sung chorus",
    "early-60s Jamaican one-drop dub poetry, 70 BPM, deep dry close-miked spoken male lead, round upright bass, organ skank, brass stabs, pedal steel cry, gospel call-and-response, auctioneer chant, yodel, sparse modal trumpet, dub scat, long gaps, no sung chorus",
    "slow country-gospel dub, 72 BPM, fingerpicked acoustic, high lonesome virtuoso pedal steel, upright bass, hand claps, gospel chorus, auctioneer chant, yodel, miles davis blue-air trumpet, tape echo, no sung chorus",
    "modal jazz dub poetry, 66 BPM, walking upright bass in no hurry, brushes, muted trumpet answers, virtuoso pedal steel, gospel choir, auctioneer chant, yodel, dub scat break, tape echo throws, no sung chorus",
    "New Orleans second-line dub poetry, 84 BPM, snare march, tuba bass, muted trumpet, virtuoso pedal steel, gospel call-and-response, auctioneer chant, yodel, dub scat, tape echo, long gaps, no sung chorus",
    "50s Beat spoken word with gospel quartet, 74 BPM, church organ, handclaps, walking bass, virtuoso pedal steel, auctioneer chant, yodel, miles davis sparse trumpet solo, dub echoes, long gaps, no sung chorus",
    "desert-country dub, 70 BPM, baritone guitar, upright bass, virtuoso pedal steel, brushed drums, gospel chorus answers, auctioneer chant, yodel, muted miles davis trumpet notes, tape echo, long gaps, no sung chorus",
]

YODELS = [
    "oh-lay-hee ... oh-lay-hoo",
    "ay-ee-oh ... lay-hee-hoo",
    "yodel-ay-ee ... oo-lay-ee",
    "hoo-lay-ee ... oh-lay-oh",
]

TRUMPET_CUES = [
    "miles in blue air, one note, no build, no show",
    "sparse modal horn, the room holds its breath",
    "one blue note, held, then the space after it",
    "muted horn climbs two steps and stops",
]

def slug_ok(s):
    return all(c.isalnum() or c in "-_" for c in s) and s == s.lower()

def main():
    blocks = []
    for fp in sorted(DATA_DIR.glob("entries_*.txt")):
        blk = [l.rstrip("\n") for l in fp.read_text().splitlines() if l.strip() and not l.startswith("#")]
        blocks.append(blk)
    if len(blocks) != 10 or any(len(b) != 32 for b in blocks):
        sys.exit(f"expected 10 axis blocks of 32, got {[len(b) for b in blocks]}")
    # interleave: every ten-day circuit walks all ten flanks once
    rows = [blocks[axis][r] for r in range(32) for axis in range(10)]
    if len(rows) != 320:
        sys.exit(f"expected 320 entries, got {len(rows)}")
    entries = []
    for n, row in enumerate(rows):
        parts = row.split(" | ")
        if len(parts) != 7:
            sys.exit(f"line {n+1}: expected 7 fields, got {len(parts)}: {row[:80]}")
        title, ref, verse, lines, refrain, chant, response = parts
        lns = [x.strip() for x in lines.split(" / ")]
        if not (8 <= len(lns) <= 24):
            sys.exit(f"line {n+1} ({title}): expected 8-24 lines, got {len(lns)}")
        import re as _re
        ch = [x.strip() for x in _re.split(r"[;/]", chant) if x.strip()]
        if len(ch) < 3:
            sys.exit(f"line {n+1} ({title}): need at least 3 chant items")
        if not slug_ok(title):
            sys.exit(f"line {n+1}: bad title slug: {title}")
        entries.append(dict(title=title, ref=ref, verse=verse, lines=lns,
                            refrain=refrain, chant=ch, response=response))
    refs = [e["ref"] for e in entries]
    dup = sorted({r for r in refs if refs.count(r) > 1})
    if dup:
        sys.exit(f"duplicate verse refs: {dup}")

    OUT.mkdir(parents=True, exist_ok=True)
    start = date(2026, 12, 26)
    for i, e in enumerate(entries):
        d = start + timedelta(days=i)
        axis = i % 10
        style = STYLES[(i + i // 10) % len(STYLES)]
        yodel = YODELS[i % len(YODELS)]
        cue = TRUMPET_CUES[(i + axis) % len(TRUMPET_CUES)]
        fname = f"{d.strftime('%Y_%m-%d')}-{e['title']}.md"
        e["date"] = d
        e["axis"] = axis
        e["file"] = fname
        L = e["lines"]
        f = e["refrain"]
        v1 = L[2:-3]
        v2 = L[-3:]
        body = f"""# {d.isoformat()} · {e['title']}

**Verse:** {e['ref']} — *"{e['verse']}"*

**Axis {axis} · {AXES[axis]}** · day {i+1} of 320 · one verse, one song, one day

**Style:** `{style}`

---

```
[Intro]
[Scat]
(pedal steel sets the room down)
{L[0]}
{L[1]}

[Verse]
{chr(10).join(v1)}

[Refrain]
{f}
{f}

[Auctioneer Chant]
{chr(10).join(e['chant'])}

[Gospel Choir]
[Call] {e['ref']}
[Response] {e['response']}

[Trumpet Solo]
({cue})

[Verse]
{chr(10).join(v2)}
(and the other flank answers)

[Yodel]
{yodel}

[Dub]
(the echo throws {L[3].split()[0]} back)
{f}
{L[2].split()[0]} ... {L[-1].split()[0]} ...

[Refrain]
{f}   (three times, earned)

[Gospel Choir]
{e['response']}   (three times)

[Dub]
(yodeling inspired scat vocal displays the joy that words can't)

[Refrain]
loose the bands / undo the load   (three times)

Selah!  Selah!  Selah!

{e['title']} is a LOVE song ... of FREEDOM

[Dub]
(yodeling gospel chorus inspired scat vocal displays the charismatic joy that words or language can't touch)
```
"""
        (OUT / fname).write_text(body)

    # master list
    lines = [
        "# 320 ortho Beat lyrics — one a day, 2026-12-26 through 2027-11-10",
        "",
        "*One verse per song, KJV; lowercase Beat register; sparse; one ten-day ortho circuit of the ten flanks repeated 32 times. "
        "Each lyric lives in `../ortho/lyrics/` and carries its own style prompt for gospel chorus, auctioneer chant, yodel, pedal steel and sparse modal trumpet.*",
        "",
        "**Start here:** [ortho/README.md](../ortho/README.md) · [New Directions for 2027](../ortho/2027-new-directions.md) · [The Ortho Register](../ortho/ortho-register.md)",
        "",
    ]
    by_axis = {a: 0 for a in range(10)}
    for c in range(32):
        lo, hi = c * 10, c * 10 + 9
        d0 = start + timedelta(days=lo)
        d1 = start + timedelta(days=hi)
        lines.append(f"## Circuit {c+1} · {d0.isoformat()} → {d1.isoformat()}")
        lines.append("")
        lines.append("| Date | Lyric | Verse | Axis |")
        lines.append("|---|---|---|---|")
        for i in range(lo, hi + 1):
            e = entries[i]
            lines.append(f"| {e['date'].isoformat()} | [{e['title']}](../ortho/lyrics/{e['file']}) | {e['ref']} | {e['axis']} · {AXES[e['axis']].split(' — ')[0]} |")
            by_axis[e['axis']] += 1
        lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("**Count by flank (32 each, 320 total):** " + " · ".join(f"{AXES[a].split(' — ')[0]} {by_axis[a]}" for a in range(10)))
    lines.append("")
    lines.append("**Soli Deo gloria.**")
    LIST.write_text("\n".join(lines) + "\n")
    print(f"wrote {len(entries)} lyric files to {OUT}")
    print(f"wrote {LIST}")
    print(f"first {entries[0]['file']} · last {entries[-1]['file']}")
    print("flanks:", {AXES[a].split(' — ')[0]: by_axis[a] for a in range(10)})

if __name__ == "__main__":
    main()
