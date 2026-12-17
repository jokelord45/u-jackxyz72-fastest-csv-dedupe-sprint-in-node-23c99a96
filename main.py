"""Fastest CSV Dedupe Sprint in Node.

The judged entry is text: a short Node program, main.mjs, written to
/output/entry.txt. Gate: UTF-8, 1-1000 characters. The judge weighs
correctness first, then speed and leanness, then clarity.

The program below reads /input/<id>.in (id from argv, else the first
*.in file in /input) and writes /output/<id>.out:
  - header printed once, unchanged;
  - exact duplicate data rows removed, first occurrence kept,
    original order preserved, rows compared as whole lines;
  - a single trailing empty line in the input ignored;
  - every output line ends with a newline.

Why it is fast: one read, one split, one pass with a Set for O(1)
row lookups, one join, one write. No per-row parsing, no sorting,
no dependencies. The header is seeded into the output but not into
the seen set, so a data row that happens to equal the header text
is still kept once, as a data row. An empty input yields an empty
output instead of a stray newline.
"""

import os

ENTRY = """import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';

// main.mjs - deduplicate CSV rows: header once, unchanged; exact duplicate
// data rows dropped, first occurrence kept in original order.
const id = process.argv[2]
  ?? readdirSync('/input').find((f) => f.endsWith('.in'))?.slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
const seen = new Set();
const out = lines.length ? [lines[0]] : []; // header, printed once
for (let i = 1; i < lines.length; i++) {
  const row = lines[i]; // rows compared as whole lines
  if (!seen.has(row)) { seen.add(row); out.push(row); }
}
mkdirSync('/output', { recursive: true });
writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');"""
MAX_CHARS = 1000


def validate(entry: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    assert entry.strip() == entry
    # The judged program must name its input/output protocol explicitly.
    assert "/input/${id}.in" in entry and "/output/${id}.out" in entry


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # The grader reads this file as another user; 0644 is required.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
