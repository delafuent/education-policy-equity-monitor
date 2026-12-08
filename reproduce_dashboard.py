"""Reconstruct the published dashboard from its embedded processed snapshot.

This is a post-publication reconstruction, not the original preprocessing code.
No third-party packages required. Raw-source harmonisation and keyword rules
are not reproduced; the published labels are preserved.
"""
import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PATTERN = r'(<script id="data" type="application/json">)(.*?)(</script>)'

def export_csv(path, rows):
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows({k: json.dumps(v, ensure_ascii=False) if isinstance(v, list) else v
                          for k, v in row.items()} for row in rows)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "docs/index.html")
    parser.add_argument("--output", type=Path, default=ROOT / "reproduction")
    parser.add_argument("--pisa-csv", type=Path, help="Optional original harmonised PISA CSV")
    args = parser.parse_args()
    html = args.source.read_text(encoding="utf-8")
    match = re.search(PATTERN, html, re.S)
    if not match:
        raise ValueError("Embedded data not found")
    data = json.loads(match.group(2))
    if args.pisa_csv:
        with args.pisa_csv.open(encoding="utf-8-sig", newline="") as f:
            raw = list(csv.DictReader(f))
        fields = list(data["pisa"][0])
        numeric = set(fields) - {"country", "domain", "oecd_comparability_note", "trend_note", "mean_source"}
        def convert(k, v):
            if v is None or v.strip() == "":
                return None
            if k in numeric:
                return int(float(v)) if k in {"cycle", "trend_comparable_2025"} else float(v)
            return v
        data["pisa"] = [{k: convert(k, row[k]) for k in fields} for row in raw
                        if row["oecd_member"] == "1" and row["is_aggregate"] == "0"
                        and int(row["cycle"]) in {2015, 2018, 2022, 2025}]
    args.output.mkdir(parents=True, exist_ok=True)
    for key in ("pisa", "reforms"):
        export_csv(args.output / (key + ".csv"), data[key])
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    rebuilt = html[:match.start(2)] + payload + html[match.end(2):]
    assert json.loads(re.search(PATTERN, rebuilt, re.S).group(2)) == data
    (args.output / "index.html").write_text(rebuilt, encoding="utf-8")
    (args.output / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f'{len(data["pisa"])} PISA observations; {len(data["reforms"])} reforms')

if __name__ == "__main__":
    main()
