"""Compare three normalized HR snapshots locally. Python 3.9+."""
import csv
import json
import sys
from collections import Counter

FIELDS = ["id", "site", "periode", "demarche"]


def read(path):
    counts = Counter()
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, []) != FIELDS:
            raise ValueError(f"{path} — en-tête attendu {','.join(FIELDS)}")
        for row in rows:
            key = tuple(cell.strip() for cell in row)
            if len(key) != len(FIELDS) or not all(key):
                raise ValueError(f"{path} — ligne {rows.line_num} invalide")
            counts[key] += 1
    return counts


def compare(expected, sent, confirmed):
    if not expected:
        raise ValueError("Population attendue vide, contrôle impossible")
    findings = []
    for key in sorted(expected.keys() | sent.keys() | confirmed.keys()):
        issues = []
        if not expected[key]:
            issues.append("hors_population")
        if expected[key] and not sent[key]:
            issues.append("transmission_non_retrouvee")
        if expected[key] and not confirmed[key]:
            issues.append("confirmation_non_retrouvee")
        for label, source in zip(("attendu", "envoi", "preuve"), (expected, sent, confirmed)):
            if source[key] > 1:
                issues.append("doublon_" + label)
        if issues:
            findings.append(dict(zip(FIELDS, key), ecarts=issues))
    return findings


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("Usage: python3 control.py attendus.csv envoyes.csv confirmes.csv")
    try:
        sources = [read(path) for path in sys.argv[1:]]
        result = compare(*sources)
    except (OSError, ValueError, csv.Error) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
    print(json.dumps(dict(attendus_uniques=len(sources[0]), anomalies=result), indent=2))
    sys.exit(1 if result else 0)
