#!/usr/bin/env python3
"""Convert a Melon Cave Appendix.md into a speakable text file for ElevenReader.

Source of truth stays the Markdown file. The output is a derived narration
script: Markdown, LaTeX, tables and URLs are turned into prose that a TTS
reader can speak without stumbling.

Usage:
    python3 tools/appendix_to_listening.py dreams/2026-12-23-the-overdue-estimate-appendix.md
    python3 tools/appendix_to_listening.py <file.md> --split
    python3 tools/appendix_to_listening.py <file.md> --stdout
    python3 tools/appendix_to_listening.py <file.md> --lexicon tools/listening-lexicon.json

No third-party packages. Python 3.10+.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import unicodedata
from pathlib import Path

# Pronunciation / reading lexicon. Keys are matched as whole words or literal
# strings before the final pass. Extend per project with --lexicon JSON.
DEFAULT_LEXICON = {
    "ODNI ICD": "O D N I, I C D",
    "ODNI": "O D N I",
    "ICD": "I C D",
    "PHIA": "P H I A",
    "NATO": "N A T O",
    "DARPA": "D A R P A",
    "FMEA": "F M E A",
    "MTBF": "M T B F",
    "MTTR": "M T T R",
    "MTTF": "M T T F",
    "SNR": "S N R",
    "WGS84": "W G S 84",
    "UTM": "U T M",
    "MGRS": "M G R S",
}

GREEK = {
    "alpha": "alpha", "beta": "beta", "gamma": "gamma", "delta": "delta",
    "epsilon": "epsilon", "zeta": "zeta", "eta": "eta", "theta": "theta",
    "iota": "iota", "kappa": "kappa", "lambda": "lambda", "mu": "mu",
    "nu": "nu", "xi": "xi", "omicron": "omicron", "pi": "pi", "rho": "rho",
    "sigma": "sigma", "tau": "tau", "upsilon": "upsilon", "phi": "phi",
    "chi": "chi", "psi": "psi", "omega": "omega",
    "Gamma": "gamma", "Delta": "delta", "Theta": "theta", "Lambda": "lambda",
    "Xi": "xi", "Pi": "pi", "Sigma": "sigma", "Phi": "phi", "Psi": "psi",
    "Omega": "omega",
}

LATEX_WORDS = {
    "times": "times",
    "cdot": "times",
    "approx": "approximately",
    "sim": "approximately",
    "lesssim": "less than or approximately",
    "gtrsim": "greater than or approximately",
    "ne": "not equal to",
    "neq": "not equal to",
    "ge": "greater than or equal to",
    "geq": "greater than or equal to",
    "le": "less than or equal to",
    "leq": "less than or equal to",
    "pm": "plus or minus",
    "mp": "minus or plus",
    "to": "to",
    "rightarrow": "to",
    "leftarrow": "from",
    "infty": "infinity",
    "sum": "sum of",
    "prod": "product of",
    "int": "integral of",
    "mid": "given",
    "vert": "given",
    "ln": "natural log of",
    "log": "log of",
    "exp": "exponential of",
    "sin": "sine of",
    "cos": "cosine of",
    "tan": "tangent of",
    "min": "minimum of",
    "max": "maximum of",
    "dots": "dot dot dot",
    "cdots": "dot dot dot",
    "ldots": "dot dot dot",
    "circ": "circle",
    "neg": "not",
    "partial": "partial",
    "nabla": "del",
}

SUPERSCRIPT_WORDS = {
    "0": "to the zero", "1": "to the one", "2": "squared", "3": "cubed",
    "4": "to the fourth", "5": "to the fifth", "6": "to the sixth",
    "7": "to the seventh", "8": "to the eighth", "9": "to the ninth",
    "-1": "to the minus one", "−1": "to the minus one",
}

DIGIT_WORDS = {
    "0": "zero", "1": "one", "2": "two", "3": "three", "4": "four",
    "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine",
}

UNICODE_SPEECH = {
    "→": " to ",
    "←": " from ",
    "≈": " approximately ",
    "≤": " at most ",
    "≥": " at least ",
    "±": " plus or minus ",
    "×": " times ",
    "÷": " divided by ",
    "σ": " sigma ",
    "λ": " lambda ",
    "ρ": " rho ",
    "μ": " mu ",
    "Δ": " delta ",
    "π": " pi ",
    "β": " beta ",
    "α": " alpha ",
    "γ": " gamma ",
    "φ": " phi ",
    "ω": " omega ",
    "ζ": " zeta ",
}


# ---------------------------------------------------------------------------
# LaTeX / math to speech
# ---------------------------------------------------------------------------

def _find_balanced(s: str, start: int) -> tuple[str, int] | None:
    """Given s[start] == '{', return (content, index_after_closing_brace)."""
    if start >= len(s) or s[start] != "{":
        return None
    depth = 0
    for i in range(start, len(s)):
        if s[i] == "{":
            depth += 1
        elif s[i] == "}":
            depth -= 1
            if depth == 0:
                return s[start + 1:i], i + 1
    return None


def _replace_braced_cmd(s: str, cmd: str, fn) -> str:
    """Replace \\cmd{...} with fn(converted content), balanced braces."""
    needle = "\\" + cmd
    out = []
    i = 0
    while True:
        j = s.find(needle, i)
        if j == -1:
            out.append(s[i:])
            break
        # Do not match a longer command name.
        after = j + len(needle)
        if after < len(s) and s[after].isalpha():
            out.append(s[i:after])
            i = after
            continue
        k = after
        while k < len(s) and s[k] == " ":
            k += 1
        if k < len(s) and s[k] == "{":
            bal = _find_balanced(s, k)
            if bal is not None:
                content, end = bal
                out.append(s[i:j])
                out.append(fn(convert_latex(content)))
                i = end
                continue
        out.append(s[i:after])
        i = after
    return "".join(out)


def _simple_sup_sub(s: str, marker: str, spoken: str) -> str:
    """Handle x^{...} and x^y for marker '^' or '_'."""
    out = []
    i = 0
    while i < len(s):
        if s[i] == marker:
            if i + 1 < len(s) and s[i + 1] == "{":
                bal = _find_balanced(s, i + 1)
                if bal is not None:
                    content, end = bal
                    content = convert_latex(content).strip()
                    if marker == "^":
                        content = _superscript(content)
                        out.append(" " + content + " ")
                    else:
                        out.append(" sub " + _subscript(content) + " ")
                    i = end
                    continue
            elif i + 1 < len(s) and (s[i + 1].isalnum()):
                content = s[i + 1]
                if marker == "^":
                    out.append(" " + _superscript(content) + " ")
                else:
                    out.append(" sub " + _subscript(content) + " ")
                i += 2
                continue
        out.append(s[i])
        i += 1
    return "".join(out)


def _superscript(content: str) -> str:
    c = content.strip()
    if c in SUPERSCRIPT_WORDS:
        return SUPERSCRIPT_WORDS[c]
    if c in DIGIT_WORDS:
        return "to the " + DIGIT_WORDS[c]
    return "to the " + c


def _subscript(content: str) -> str:
    c = content.strip()
    if c in DIGIT_WORDS:
        return DIGIT_WORDS[c]
    return c


def convert_latex(expr: str) -> str:
    """Best-effort conversion of a LaTeX math expression to spoken English."""
    s = expr.strip()

    # Delimiters and spacing commands.
    s = s.replace("\\left", "").replace("\\right", "")
    s = s.replace("\\,", " ").replace("\\;", " ").replace("\\:", " ")
    s = s.replace("\\!", "").replace("\\quad", " ").replace("\\qquad", " ")
    s = s.replace("\\ ", " ").replace("~", " ")
    s = s.replace("{,}", ",")

    # Wrappers whose content should be kept.
    for cmd in ("text", "mathrm", "mathbf", "mathit", "mathsf", "mathtt",
                "operatorname", "textrm", "textbf", "mbox"):
        s = _replace_braced_cmd(s, cmd, lambda c: c)

    # Structural commands.
    while "\\frac" in s or "\\dfrac" in s or "\\tfrac" in s:
        for fcmd in ("frac", "dfrac", "tfrac"):
            if "\\" + fcmd in s:
                s = _replace_frac(s, fcmd)

    s = _replace_braced_cmd(s, "sqrt", lambda c: "square root of " + c)

    for cmd, suffix in (("bar", "bar"), ("hat", "hat"), ("tilde", "tilde"),
                        ("vec", "vector"), ("dot", "dot")):
        s = _replace_braced_cmd(s, cmd, lambda c, suf=suffix: c + " " + suf)
        s = re.sub(r"\\" + cmd + r"\s+([A-Za-z0-9])", r"\1 " + suffix, s)

    # Superscripts / subscripts.
    s = _simple_sup_sub(s, "^", "to the")
    s = _simple_sup_sub(s, "_", "sub")

    # Handle Greek before dropping backslashes, but don't eat longer words.
    for name in sorted(GREEK, key=len, reverse=True):
        s = re.sub(r"\\" + name + r"(?![A-Za-z])", " " + GREEK[name] + " ", s)

    # Other named commands.
    def latex_word_repl(m: re.Match) -> str:
        name = m.group(1)
        if name in LATEX_WORDS:
            return " " + LATEX_WORDS[name] + " "
        if name in ("%",):
            return " percent "
        return " "

    s = re.sub(r"\\([A-Za-z]+)", latex_word_repl, s)
    s = s.replace("\\%", " percent ").replace("%", " percent ")
    s = s.replace("\\{", " set of ").replace("\\}", " ")

    # Operators and relations.
    s = s.replace("=", " equals ")
    s = s.replace("+", " plus ")
    s = s.replace("−", "-")
    s = re.sub(r"(?<![A-Za-z0-9])-(?![A-Za-z0-9])", " minus ", s)
    s = s.replace("<=", " at most ").replace(">=", " at least ")
    s = s.replace("<", " less than ").replace(">", " greater than ")
    s = s.replace("/", " over ")
    s = s.replace("|", " given ")
    s = s.replace("&", " and ")

    # Probability notation P(H | E) -> "probability of H given E".
    s = re.sub(r"\bP\s*\(([^()]*)\)", r"probability of \1", s)

    # Remaining punctuation cleanup.
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s+([,.;:])", r"\1", s)
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"\s+\)", ")", s)
    return s.strip()


def _replace_frac(s: str, cmd: str) -> str:
    """Replace \\frac{a}{b} (and \\frac ab) with 'a over b'."""
    needle = "\\" + cmd
    out = []
    i = 0
    while True:
        j = s.find(needle, i)
        if j == -1:
            out.append(s[i:])
            break
        after = j + len(needle)
        if after < len(s) and s[after].isalpha():
            out.append(s[i:after])
            i = after
            continue
        k = after
        while k < len(s) and s[k] == " ":
            k += 1

        def read_arg(pos: int) -> tuple[str, int] | None:
            while pos < len(s) and s[pos] == " ":
                pos += 1
            if pos >= len(s):
                return None
            if s[pos] == "{":
                bal = _find_balanced(s, pos)
                if bal is None:
                    return None
                return bal
            # Single-token argument.
            m = re.match(r"[A-Za-z0-9]", s[pos:])
            if m:
                return s[pos], pos + 1
            return None

        a = read_arg(k)
        if a is None:
            out.append(s[i:after])
            i = after
            continue
        num, pos2 = a
        b = read_arg(pos2)
        if b is None:
            out.append(s[i:after])
            i = after
            continue
        den, end = b
        out.append(s[i:j])
        out.append(convert_latex(num) + " over " + convert_latex(den))
        i = end
    return "".join(out)


# ---------------------------------------------------------------------------
# Markdown to speech
# ---------------------------------------------------------------------------

def url_to_speech(url: str) -> str:
    u = re.sub(r"^https?://", "", url.strip())
    u = re.sub(r"^www\.", "", u)
    u = u.split("#", 1)[0].rstrip("/")
    if not u:
        return ""
    # Keep a short human label: domain plus a short path only when clean.
    domain, _, path = u.partition("/")
    spoken = domain.replace(".", " dot ")
    if path and len(path) <= 24 and not re.search(r"[?&=]", path):
        spoken += " slash " + path.replace("/", " slash ")
    return spoken


def convert_inline(text: str) -> str:
    """Convert one line of Markdown prose to speakable prose."""
    s = text

    # Preserve inline math, convert it, then protect it from later passes.
    math_tokens: list[str] = []

    def math_repl(m: re.Match) -> str:
        body = m.group(1)
        spoken = convert_latex(body)
        math_tokens.append(spoken)
        return f"\x00MATH{len(math_tokens) - 1}\x00"

    s = re.sub(r"(?<!\\)\$\$(.+?)\$\$", math_repl, s)
    s = re.sub(r"(?<!\\)\$(?!\$)([^$\n]+?)(?<!\\)\$", math_repl, s)

    # Links: keep the label; if the label is a bare URL, speak its domain.
    def link_repl(m: re.Match) -> str:
        label, url = m.group(1), m.group(2)
        label = re.sub(r"[*_`]", "", label).strip()
        if re.fullmatch(r"https?://\S+", label):
            return url_to_speech(label)
        if not label:
            return url_to_speech(url)
        return label

    s = re.sub(r"\[([^\]]*)\]\(([^)]+)\)", link_repl, s)

    # Autolinks and bare URLs.
    s = re.sub(r"<(https?://[^>]+)>", lambda m: url_to_speech(m.group(1)), s)
    s = re.sub(r"(?<![(\[<\w])https?://[^\s)>\]]+",
               lambda m: url_to_speech(m.group(0)), s)

    # HTML tags.
    s = re.sub(r"<[^>]+>", " ", s)

    # Heading / emphasis / code markers.
    s = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", s)
    s = s.replace("**", "").replace("__", "")
    s = re.sub(r"(?<!\w)[*_]([^*_\n]+)[*_](?!\w)", r"\1", s)
    s = s.replace("`", "")
    s = re.sub(r"\\[*_`#]", "", s)

    # Entities and common symbols.
    replacements = {
        "&amp;": " and ", "&nbsp;": " ", "&mdash;": " — ", "&ndash;": "–",
        "§": " section ", "≈": " approximately ", "→": " to ",
        "←": " from ", "≤": " at most ", "≥": " at least ",
        "±": " plus or minus ", "×": " times ", "÷": " divided by ",
        "—": ", ", "–": " to ", "…": "...",
    }
    for k, v in replacements.items():
        s = s.replace(k, v)
    for k, v in UNICODE_SPEECH.items():
        s = s.replace(k, v)

    # Abbreviations and symbols in prose.
    s = re.sub(r"\be\.g\.,?", "for example,", s)
    s = re.sub(r"\bi\.e\.,?", "that is,", s)
    s = re.sub(r"\betc\.", "and so on.", s)
    s = re.sub(r"\bvs\.?(?=\s|$)", "versus", s)
    s = re.sub(r"(?<![A-Za-z])>(?=\d)", "greater than ", s)
    s = re.sub(r"(?<![A-Za-z])<(?=\d)", "less than ", s)
    s = re.sub(r"~(?=\d)", "about ", s)
    s = s.replace("&", " and ")

    # arXiv identifiers: say the name, keep the number.
    s = re.sub(r"arXiv:\s*([0-9.]+)", r"archive \1", s)

    # Bare domains (gjopen.com, forecastbench.org) are spoken as dot-com words.
    s = re.sub(
        r"\b([A-Za-z0-9-]+)\.(com|org|gov|edu|net|io|dev|ai|co)\b",
        lambda m: m.group(1) + " dot " + m.group(2), s)

    # Remaining currency-like dollars.
    s = re.sub(r"\$(\d[\d,]*(?:\.\d+)?)", r"\1 dollars", s)
    s = s.replace("$", "")

    # Lexicon (whole-word/literal).
    for src, dst in current_lexicon.items():
        s = re.sub(r"(?<![A-Za-z])" + re.escape(src) + r"(?![A-Za-z])", dst, s)

    # Restore math.
    def restore(m: re.Match) -> str:
        return math_tokens[int(m.group(1))]

    s = re.sub(r"\x00MATH(\d+)\x00", restore, s)

    # Whitespace cleanup.
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\s+([,.;:!?])", r"\1", s)
    s = s.strip()
    if s.startswith("probability of"):
        s = "Probability of" + s[len("probability of"):]
    return s


def _split_table_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def convert_table(rows: list[str]) -> list[str]:
    """Turn a Markdown table into spoken sentences, one per data row."""
    parsed = [_split_table_row(r) for r in rows]
    if len(parsed) < 2:
        return [" ".join(" ".join(r) for r in parsed)]
    headers = [convert_inline(h) for h in parsed[0]]
    body = parsed[2:] if len(parsed) > 2 else []
    out = []
    for row in body:
        cells = [convert_inline(c) for c in row]
        if not any(cells):
            continue
        # Speak as "Header: cell. Header: cell." keeping it readable.
        parts = []
        for i, cell in enumerate(cells):
            if not cell:
                continue
            header = headers[i] if i < len(headers) and headers[i] else ""
            if i == 0:
                parts.append(cell)
            elif header:
                parts.append(f"{header}: {cell}")
            else:
                parts.append(cell)
        sentence = ". ".join(p for p in parts if p)
        sentence = sentence.rstrip(". ") + "."
        out.append(sentence)
        out.append("")
    return out


def convert_heading(line: str) -> str:
    m = re.match(r"^(#{1,6})\s+(.*?)\s*#*$", line)
    if not m:
        return line
    level = len(m.group(1))
    text = m.group(2).strip()
    # Keep the heading dash as a colon rather than a comma.
    text = text.replace(" — ", ": ").replace("—", ":")
    text = convert_inline(text)
    text = re.sub(r"\s+:", ":", text)
    text = text.replace(" - ", " ")
    text = re.sub(r"\s+", " ", text).strip(" .")
    if level == 1:
        if text.lower().startswith("appendix"):
            if not text.lower().startswith("appendix:"):
                text = "Appendix: " + text[len("appendix"):].lstrip(" :")
            return text + "."
        return text + "."
    if level == 2:
        # "1. Foo" -> "Section 1. Foo."
        m2 = re.match(r"^(\d+(?:\.\d+)*|[IVXLC]+)\.?\s+(.*)$", text)
        if m2:
            return f"Section {m2.group(1)}. {m2.group(2)}."
        return text + "."
    if level == 3:
        m3 = re.match(r"^([A-Z])\.?\s+(.*)$", text)
        if m3:
            return f"Part {m3.group(1)}. {m3.group(2)}."
        return text + "."
    return text + "."


def convert_markdown(md: str, source_name: str = "") -> str:
    lines = md.splitlines()
    out: list[str] = []
    i = 0
    in_code = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Fenced code blocks: skip code fences, keep the language name unspoken
        # and keep short code as plain text; long code is not narration material.
        if stripped.startswith("```"):
            in_code = not in_code
            i += 1
            continue
        if in_code:
            i += 1
            continue

        # Table block.
        if stripped.startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i])
                i += 1
            for sentence in convert_table(block):
                out.append(sentence)
            if out and out[-1] != "":
                out.append("")
            continue

        # Horizontal rule.
        if re.match(r"^\s*([-*_])\1{2,}\s*$", line):
            out.append("")
            i += 1
            continue

        # Headings.
        if re.match(r"^#{1,6}\s", stripped):
            out.append(convert_heading(stripped))
            out.append("")
            i += 1
            continue

        # Blank line -> paragraph break.
        if not stripped:
            if out and out[-1] != "":
                out.append("")
            i += 1
            continue

        # Blockquote.
        if stripped.startswith(">"):
            stripped = stripped.lstrip("> ").strip()
            if not stripped:
                i += 1
                continue

        # List item.
        list_m = re.match(r"^\s*(?:[-*+]|\d+[.)])\s+(.*)$", line)
        if list_m:
            content = convert_inline(list_m.group(1))
            if content:
                out.append(content)
                out.append("")
            i += 1
            continue

        # Normal paragraph line: join wrapped lines inside a paragraph later.
        content = convert_inline(line)
        if content:
            # Join with previous line if previous line is prose in same para.
            if out and out[-1] != "" and not out[-1].endswith((".", "!", "?", ":", ";")):
                out[-1] = out[-1] + " " + content
            else:
                out.append(content)
        i += 1

    # Collapse multiple blank lines.
    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Sentences separated by newlines inside paragraphs are fine; keep paragraphs.
    text = re.sub(r"[ \t]+\n", "\n", text)
    return text.strip() + "\n"


def find_residuals(text: str) -> list[str]:
    """Find markup or LaTeX that would be read aloud badly."""
    issues = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if re.search(r"\\[A-Za-z]+", line):
            issues.append(f"{lineno}: backslash command: {line.strip()[:100]}")
        if "$" in line:
            issues.append(f"{lineno}: dollar sign: {line.strip()[:100]}")
        if re.search(r"(^|\s)[#*_`]{2,}", line):
            issues.append(f"{lineno}: markdown marker: {line.strip()[:100]}")
        if "|" in line:
            issues.append(f"{lineno}: pipe: {line.strip()[:100]}")
        if re.search(r"https?://", line):
            issues.append(f"{lineno}: raw URL: {line.strip()[:100]}")
    return issues


def slugify(s: str) -> str:
    s = s.replace("—", "-").replace("–", "-").replace("→", " to ")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s.lower()).strip("-")
    return s[:60] or "section"


def split_sections(md: str, speech: str) -> dict[str, str]:
    """Split Markdown and matching speech output by level-2 headings."""
    # Simple approach: split speech on our spoken "Section " headings is lossy.
    # Instead split source by ## headings and convert each chunk with the title.
    lines = md.splitlines()
    title_line = next((ln for ln in lines if ln.startswith("# ")), "")
    title = convert_heading(title_line) if title_line else ""
    chunks: list[tuple[str, list[str]]] = []
    current_label = "opening"
    current_lines: list[str] = []
    for ln in lines:
        if ln.startswith("## "):
            chunks.append((current_label, current_lines))
            current_label = ln[3:].strip()
            current_lines = [ln]
        else:
            current_lines.append(ln)
    chunks.append((current_label, current_lines))

    result = {}
    for idx, (label, chunk_lines) in enumerate(chunks):
        chunk_md = "\n".join(chunk_lines).strip()
        if not chunk_md:
            continue
        chunk_speech = convert_markdown(chunk_md)
        if idx == 0:
            fname = "00-opening.txt"
        else:
            m = re.match(r"(\d+(?:\.\d+)*|[A-Z])\.?\s+(.*)", label)
            num = m.group(1) if m else f"{idx:02d}"
            name = m.group(2) if m else label
            if num.isdigit():
                num = f"{int(num):02d}"
            fname = f"{num}-{slugify(name)}.txt"
        result[fname] = chunk_speech
    return result


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

current_lexicon: dict[str, str] = dict(DEFAULT_LEXICON)


def main(argv: list[str] | None = None) -> int:
    global current_lexicon
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("source", help="Appendix Markdown file")
    ap.add_argument("--out", "-o", help="Output directory (default: listening/<slug>/)")
    ap.add_argument("--split", action="store_true", help="Write one .txt per ## section")
    ap.add_argument("--stdout", action="store_true", help="Print to stdout, write no files")
    ap.add_argument("--lexicon", help="JSON file of extra pronunciation replacements")
    ap.add_argument("--wpm", type=int, default=150, help="Words per minute estimate (default 150)")
    args = ap.parse_args(argv)

    src = Path(args.source)
    if not src.exists():
        print(f"error: no such file: {src}", file=sys.stderr)
        return 2
    md = src.read_text(encoding="utf-8")

    if args.lexicon:
        extra = json.loads(Path(args.lexicon).read_text(encoding="utf-8"))
        current_lexicon.update({str(k): str(v) for k, v in extra.items()})

    speech = convert_markdown(md, src.name)
    words = len(speech.split())
    minutes = words / args.wpm
    residuals = find_residuals(speech)

    if args.stdout:
        sys.stdout.write(speech)
        return 1 if residuals and getattr(args, "strict", False) else 0

    slug = src.name[:-3] if src.name.endswith(".md") else src.stem
    repo_root = Path(__file__).resolve().parent.parent
    out_dir = Path(args.out) if args.out else repo_root / "listening" / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.split:
        sections = split_sections(md, speech)
        for fname, text in sections.items():
            (out_dir / fname).write_text(text, encoding="utf-8")
        print(f"wrote {len(sections)} section files to {out_dir}/")
    else:
        out_file = out_dir / "appendix.speech.txt"
        out_file.write_text(speech, encoding="utf-8")
        print(f"wrote {out_file}")

    manifest = out_dir / "MANIFEST.md"
    manifest.write_text(
        "\n".join([
            f"# Listening script — {src.stem}",
            "",
            f"- Source: `{src}`",
            f"- Generated: {dt.date.today().isoformat()}",
            f"- Words: {words}",
            f"- Estimated audio: {minutes:.1f} min at {args.wpm} wpm (1.0x)",
            f"- Format: plain text, safe for ElevenReader upload",
            "",
            "## Upload",
            "",
            "ElevenReader → + → Upload a file → choose the `.txt` file(s).",
            "Upload all sections first, then press play on the section you want.",
            "",
            "## Residual markup check",
            "",
        ] + ([f"- {r}" for r in residuals] if residuals else ["- clean: no raw LaTeX, dollar signs, tables, Markdown markers or URLs."])
          + ["", "Written companion (full links, tables, math): `" + str(src) + "`", ""]
        ) + "\n"
    )
    print(f"{words} words, about {minutes:.1f} min at {args.wpm} wpm; residual checks: {len(residuals)}")
    for r in residuals[:10]:
        print("  !", r)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
