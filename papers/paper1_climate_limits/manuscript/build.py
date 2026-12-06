"""Build the Phase 1 manuscript: fill {{placeholders}} from the claims file, number the citations in order
of first use from references.json (this folder), write manuscript.md and references_status.md, and run
pandoc (xelatex) for the PDF.

    py -3 build.py              # all placeholders must be filled
    py -3 build.py --draft      # unfilled placeholders are printed as [[key]] (draft only, never posted)
    py -3 build.py --no-pdf
    py -3 build.py --docx       # also write manuscript_review_copy.docx (PNG figures), to upload to Google Docs
    py -3 build.py --release    # the copy to post: no running header, "Preprint" date line; refused while a
                                # placeholder, a [[...]] mark, a draft note or a cited reference not checked
                                # by the author (checked_by_author in references.json) is left
    py -3 build.py --release --docx   # also write manuscript_submission.docx: the Word file to post, without
                                      # the review note, equation numbers written out

Claims come from ../results/claims.json, written by
../claims.py (every number in the text comes from a result file). Long text blocks
(results paragraphs, abstract) are written in text/<key>.md and filled the same way, so that their own
numbers are placeholders too. Tables come from results/tables/<key>.md, written by tables.py.

A placeholder may carry a format after a colon: {{key:word}} prints a whole number from 0 to 10 as a
word ("no" for 0), {{key:hours}} adds "hour" or "hours" ("no hour" for 0).
"""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
CLAIMS = PAPER / "results" / "claims.json"
TABLES = PAPER / "results" / "tables"   # written by tables.py
REFS = HERE / "references.json"
TEXT = HERE / "text"
PH = re.compile(r"\{\{([A-Za-z0-9_:]+)\}\}")


def _initials(given: str) -> str:
    """APA initials of a given name: "Chi-Chuan" -> "C.-C.", "Gerardo A. Rivera" -> "G. A. R.", "A.Y." -> "A. Y."."""
    out = []
    for part in re.split(r"[\s.]+", given.strip()):
        pieces = [p for p in re.split(r"[-‐]", part) if p]
        if pieces:
            out.append("-".join(p[0] + "." for p in pieces))
    return " ".join(out)


def _apa_name(name: str) -> str:
    """A person is stored as "Family, Given" and printed "Family, G."; a name without a comma is an organization."""
    name = name.replace("‐", "-")
    if ", " not in name:
        return name
    fam, giv = name.split(", ", 1)
    ini = _initials(giv)
    return f"{fam}, {ini}" if ini else fam


def apa_authors(a: list[str]) -> str:
    """Author list in APA 7 form: all names up to 20; from 21, the first 19, an ellipsis and the last."""
    n = [_apa_name(x) for x in a]
    if len(n) > 20:
        return ", ".join(n[:19]) + ", . . . " + n[-1]
    if len(n) == 1:
        return n[0]
    return ", ".join(n[:-1]) + ", & " + n[-1]


def _end(s: str) -> str:
    """A full stop after a title or a venue, unless it already ends with one (or with ? or !)."""
    s = s.strip()
    return s if s.endswith((".", "?", "!")) else s + "."


def fmt_ref(r: dict) -> str:
    """One reference in APA 7 order: authors (year). Title. Venue. DOI or address, then the access date where
    the data provider asks for one."""
    a = r.get("authors") or []
    if isinstance(a, str):
        a = [a]
    auth = apa_authors(a)
    year = r.get("year") or "n.d."
    parts = [f"{auth} ({year}). {_end(r['title'])}"]
    if r.get("venue"):
        parts.append(f" {_end(r['venue'])}")
    if r.get("doi"):
        parts.append(f" <https://doi.org/{r['doi']}>")
    elif r.get("url"):
        parts.append(f" <{r['url']}>")
    if r.get("accessed"):
        parts.append(f" (accessed on {r['accessed']})")
    return "".join(parts)


WORDS = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]


def formatted(claim: dict, form: str, key: str) -> str:
    """The text of a claim, or a word form of it: "word" (0 to 10 as words) or "hours" (with its unit)."""
    if not form:
        return str(claim["text"])
    v = claim.get("value")
    if not isinstance(v, (int, float)) or float(v) != int(v) or not 0 <= v <= 10 and form == "word":
        raise ValueError(f"{key}:{form} needs a whole number" + (" from 0 to 10" if form == "word" else "") + f", got {v!r}")
    n = int(v)
    if form == "word":
        return WORDS[n]
    if form == "hours":
        return "no hour" if n == 0 else f"{claim['text']} hour" + ("" if n == 1 else "s")
    raise ValueError(f"unknown format {form} in {{{{{key}:{form}}}}}")


def make_docx(text: str, release: bool = False) -> int:
    """Write a Word copy from the built text, with PNG figures instead of PDF. Word drops \\tag{n}, so each
    equation number is written out after its equation. The draft build writes manuscript_review_copy.docx, with a
    note on top saying that the copy is for reading and comments only (the paper is rebuilt from the source
    files); the release build writes manuscript_submission.docx, without the note, for a server that asks for Word."""
    today = dt.date.today().strftime("%d %B %Y").lstrip("0")
    note = (f"*Review copy, built on {today} from `manuscript.src.md`, `text/*.md` and the claims file. "
            "Every number comes from the build: a number changed here does not change the paper. "
            "Write changes as comments or suggestions; they go back into the source files, and the paper is built again.*\n\n")
    name = "manuscript_submission.docx" if release else "manuscript_review_copy.docx"
    body = re.sub(r"(\]\([^)]*?)\.pdf\)\{", r"\1.png){", text)
    body = re.sub(r"\\tag\{(\d+)\}", r"\\qquad (\1)", body)
    if not release:
        m = re.match(r"---\n.*?\n---\n", body, flags=re.S)
        body = body[:m.end()] + "\n" + note + body[m.end():] if m else note + body
    cmd = ["pandoc", "-f", "markdown", "-o", name, "--resource-path", str(HERE)]
    try:
        subprocess.run(cmd, cwd=HERE, check=True, input=body.encode("utf-8"))
    except (FileNotFoundError, subprocess.CalledProcessError) as err:
        print(f"pandoc failed for the docx ({err})")
        return 1
    print(f"built {name}")
    return 0


def main() -> int:
    draft = "--draft" in sys.argv
    release = "--release" in sys.argv
    if draft and release:
        print("--draft and --release exclude each other")
        return 1
    src = (HERE / "manuscript.src.md").read_text(encoding="utf-8")
    claims = json.loads(CLAIMS.read_text(encoding="utf-8")) if CLAIMS.exists() else {}
    refs = {r["key"]: r for r in json.loads(REFS.read_text(encoding="utf-8"))}
    today = dt.date.today().strftime("%d %B %Y").lstrip("0")
    claims.setdefault("build_date", {"text": today})
    claims["status_line"] = {"text": f"Preprint, {today}. Not peer reviewed." if release else
                             f"Draft 0.1, {today}. Not checked by the author. Not peer reviewed."}
    missing: list[str] = []

    def fill(m: re.Match) -> str:
        key, _, form = m.group(1).partition(":")
        if key == "references":
            return m.group(0)
        for folder in (TABLES, TEXT):
            f = folder / f"{key}.md"
            if f.exists() and not form:
                return PH.sub(fill, f.read_text(encoding="utf-8").strip())
        if key in claims:
            return formatted(claims[key], form, key)
        missing.append(m.group(1))
        return f"[[{m.group(1)}]]"

    text = PH.sub(fill, src)
    # the short abstract for the forms of preprint servers (250 words at most), filled from the same claims
    short_src = TEXT / "abstract_short.md"
    if short_src.exists():
        short = PH.sub(fill, short_src.read_text(encoding="utf-8").strip())
        n_words, n_chars = len(short.split()), len(short)
        (HERE / "abstract_short.txt").write_text(short + "\n", encoding="utf-8")
        print(f"short abstract: {n_words} words, {n_chars} characters (abstract_short.txt)")
        if n_words > 250:
            missing.append(f"abstract_short is {n_words} words, more than 250")
        # arXiv's abstract field takes ASCII only, 1,920 characters at most (info.arxiv.org/help/prep, 1 Dec 2026)
        ascii_short = short.replace("°C", "$^\\circ$C")
        for a, b in ((" ", " "), (" ", " "), (" ", " "), ("–", "-"), ("−", "-"), ("’", "'")):
            ascii_short = ascii_short.replace(a, b)
        bad = sorted({c for c in ascii_short if ord(c) > 127})
        (HERE / "abstract_short_arxiv.txt").write_text(ascii_short + "\n", encoding="ascii", errors="replace")
        print(f"short abstract for arXiv: {len(ascii_short)} characters (abstract_short_arxiv.txt)")
        if bad or len(ascii_short) > 1920:
            missing.append(f"abstract_short_arxiv: non-ASCII {bad} or {len(ascii_short)} characters (1,920 at most)")
    order: list[str] = []

    def cite(m: re.Match) -> str:
        keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
        for k in keys:
            if k not in refs:
                raise KeyError(f"unknown reference {k}")
            if k not in order:
                order.append(k)
        nums = sorted(order.index(k) + 1 for k in keys)
        out, i = [], 0
        while i < len(nums):
            j = i
            while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
                j += 1
            out.append(str(nums[i]) if j == i else (f"{nums[i]}, {nums[j]}" if j == i + 1 else f"{nums[i]}–{nums[j]}"))
            i = j + 1
        return "[" + ", ".join(out) + "]"

    text = re.sub(r"\[(@[^\]]+)\]", cite, text)
    not_by_author = [k for k in order if not refs[k].get("checked_by_author")]
    weak = [str(i + 1) for i, k in enumerate(order) if refs[k].get("status") in ("title-only", "could-not-open")]
    note = ""
    if not_by_author and not release:
        note = (f"*Draft note, to remove before posting: {len(not_by_author)} of {len(order)} references have not been "
                "checked by the author." + (f" Only the title was confirmed for references {', '.join(weak)}." if weak else "")
                + " See `references_status.md`.*\n\n")
    text = text.replace("{{references}}", note + "\n".join(f"{i + 1}. {fmt_ref(refs[k])}" for i, k in enumerate(order)))
    if release:
        # a release copy carries no draft mark: every check below must pass, or nothing is written
        problems = []
        if missing:
            problems.append("unfilled placeholders: " + ", ".join(sorted(set(missing))))
        if "[[" in text:
            problems.append(f"{text.count('[[')} unresolved [[...]] mark(s)")
        for mt in re.finditer(r"draft note", text, flags=re.I):
            problems.append("draft note left: ..." + text[max(0, mt.start() - 60):mt.end() + 60].replace("\n", " ") + "...")
        if re.search(r"(?m)^date:.*draft", text, flags=re.I):
            problems.append("the date line still says draft")
        if not_by_author:
            problems.append(f"{len(not_by_author)} of {len(order)} cited references not checked by the author "
                            f"(checked_by_author in references.json): " + ", ".join(not_by_author))
        if problems:
            print("release refused:")
            for p in problems:
                print("  -", p)
            return 1
    (HERE / "manuscript.md").write_text(text, encoding="utf-8")
    with open(HERE / "references_status.md", "w", encoding="utf-8") as f:
        f.write("# Status of each reference\n\nMade by `build.py` from `../literature/references.json`. The status is "
                "how each source was checked; only the author column makes a reference checked.\n\n| No. | Key | Status | Author | Used for |\n|---:|:---|:---|:---|:---|\n")
        for i, k in enumerate(order):
            r = refs[k]
            f.write(f"| {i + 1} | {k} | {r.get('status', '')} | {'checked' if r.get('checked_by_author') else 'not yet'} | "
                    f"{', '.join(r.get('used_for') or [])} |\n")
    print(f"{len(order)} references cited")
    if missing:
        print("unfilled placeholders:", ", ".join(sorted(set(missing))))
        if not draft:
            return 1
    if "--docx" in sys.argv and make_docx(text, release) != 0:
        return 1
    if "--no-pdf" in sys.argv:
        return 0
    # the draft carries a running header; the release copy has none (page numbers only)
    head = ("" if release else "\\fancyhead[L]{\\footnotesize draft -- not checked by the author -- not peer reviewed}\n")
    rule = "0pt" if release else "0.3pt"
    (HERE / "header.tex").write_text(
        "\\usepackage{booktabs}\n\\catcode`≤=\\active\n\\protected\\def≤{\\ensuremath{\\leq}}\n"
        "\\catcode`≥=\\active\n\\protected\\def≥{\\ensuremath{\\geq}}\n\\usepackage{float}\n\\floatplacement{figure}{H}\n\\usepackage{caption}\n"
        "\\captionsetup{font=small,labelfont=bf}\n\\usepackage{microtype}\n\\usepackage{xurl}\n\\usepackage{fancyhdr}\n"
        "\\pagestyle{fancy}\n\\fancyhf{}\n" + head +
        "\\fancyfoot[C]{\\footnotesize\\thepage}\n\\renewcommand{\\headrulewidth}{" + rule + "}\n", encoding="utf-8")
    cmd = ["pandoc", "manuscript.md", "-o", "manuscript.pdf", "--pdf-engine=xelatex", "-V", "geometry:margin=2.2cm",
           "-V", "fontsize=10pt", "-V", "papersize=a4", "-V", "colorlinks=true", "-V", "linkcolor=black",
           "-V", "urlcolor=black", "-H", "header.tex", "--resource-path", str(HERE)]
    try:
        subprocess.run(cmd, cwd=HERE, check=True)
    except (FileNotFoundError, subprocess.CalledProcessError) as err:
        print(f"pandoc failed ({err}); manuscript.md is up to date, manuscript.pdf is not")
        return 1
    print("built manuscript.pdf")
    return 0


if __name__ == "__main__":
    sys.exit(main())
