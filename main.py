"""Write the judged entry: a short Node program (main.mjs) that deduplicates CSV rows fast and correctly (1000 chars max)."""
import os

ENTRY = "import { readFileSync, writeFileSync, readdirSync, mkdirSync } from 'node:fs';\n\n// main.mjs - deduplicate CSV rows: header once, unchanged; exact duplicate\n// data rows dropped, first occurrence kept in original order.\nconst id = process.argv[2]\n  ?? readdirSync('/input').find((f) => f.endsWith('.in'))?.slice(0, -3);\nconst lines = readFileSync(`/input/${id}.in`, 'utf8').split('\\n');\nif (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line\nconst seen = new Set();\nconst out = lines.length ? [lines[0]] : []; // header, printed once\nfor (let i = 1; i < lines.length; i++) {\n  const row = lines[i]; // rows compared as whole lines\n  if (!seen.has(row)) { seen.add(row); out.push(row); }\n}\nmkdirSync('/output', { recursive: true });\nwriteFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');"


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
