"""Run offline from any directory with python -B check.py."""
import csv
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
HEADERS = {'01-Finance-Second-Brain/audit_table.csv': 'claim_or_omission source page '
                                            'evidence issue_type severity '
                                            'correction',
 '02-UPI-Research-Sprint/source_log.csv': 'source url date type authority '
                                          'accuracy currency purpose '
                                          'traceability total_15 keep reason',
 '02-UPI-Research-Sprint/verification.csv': 'claim tool_value primary_url '
                                            'period units primary_value match '
                                            'notes',
 '03-Sector-Pulse-Note/claim_evidence_matrix.csv': 'claim source_1 position_1 '
                                                   'source_2 position_2 '
                                                   'source_3 position_3 '
                                                   'strength limitation'}
PAGES = ['01-Finance-Second-Brain/README.md',
 '01-Finance-Second-Brain/sources.md',
 '01-Finance-Second-Brain/summary_checklist.md',
 '02-UPI-Research-Sprint/README.md',
 '03-Sector-Pulse-Note/README.md',
 '03-Sector-Pulse-Note/sector_pulse_note.md',
 'README.md']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as stream:
        data = list(csv.reader(stream, strict=True))
    require(data and data[0] == HEADERS[name].split(), f"Check columns in {name}")
    for i, row in enumerate(data[1:], 2):
        require(len(row) == len(data[0]), f"Check {name} row {i}")
    return data[1:]


def check_files():
    for name in PAGES:
        require((ROOT / name).read_text(encoding="utf-8").strip(), f"Empty page: {name}")
    for name in HEADERS:
        rows(name)
    links = 0
    for p in ROOT.rglob("*"):
        parts = {part.lower() for part in p.relative_to(ROOT).parts}
        if parts & {".git", "__pycache__", ".venv"}:
            continue
        require(not p.is_symlink(), "Check for unexpected symbolic links")
        require(not parts & {"private", "submissions"}, "Move private drafts outside this repository")
        if not p.is_file():
            continue
        require(not p.name.lower().startswith((".env", "a1_", "a2_")) and
                p.suffix.lower() not in {".pem", ".key", ".p12", ".xlsx", ".xlsm"},
                "Remove private files before publication")
        if p.suffix.lower() not in {".md", ".csv", ".py", ".txt", ".yml", ".json", ".yaml"}:
            continue
        content = p.read_text(encoding="utf-8")
        require(not re.search(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}|(?:github_pat_|ghp_|sk-)[\w-]{18,}", content),
                f"Check possible private information in {p.name}")
        if p.suffix != ".md":
            continue
        for target in re.findall(r"\]\(([^)]+)\)", content):
            url = urlsplit(target)
            if url.scheme or not url.path:
                continue
            dest = (p.parent / unquote(url.path)).resolve()
            if dest.is_dir():
                dest = dest / "README.md"
            require(dest.is_relative_to(ROOT) and dest.is_file(), f"Broken link in {p.name}")
            links += 1
    print(f"Validated {len(HEADERS)} CSV layouts and {links} local links.")


def check_day():
    for i, row in enumerate(rows("02-UPI-Research-Sprint/source_log.csv"), 2):
        scores = row[4:9]
        require(all(s in ("", "1", "2", "3") for s in scores), f"Invalid source score, row {i}")
        total = str(sum(map(int, scores))) if all(scores) else ""
        require(row[9] == total, f"Incorrect total out of 15, row {i}")
    for i, row in enumerate(rows("02-UPI-Research-Sprint/verification.csv"), 2):
        claim, tool, link, period, units, source, match, notes = (s.strip() for s in row)
        if not match:
            continue
        url = urlsplit(link)
        require(match.lower() in ("yes", "no") and all([claim, tool, period, units, source])
                and url.scheme == "https" and url.hostname and not url.username and not url.password,
                f"Incomplete verification, row {i}")
        require(match.lower() != "no" or notes, f"Explain the difference, row {i}")
    print("Checked source scores and verification fields. Open citations manually.")

if __name__ == "__main__":
    check_files()
    check_day()
