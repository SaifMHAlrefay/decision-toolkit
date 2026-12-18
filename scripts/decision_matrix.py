"""Weighted decision matrix with ranking and a sensitivity test on the heaviest weight."""
import argparse, csv, io, sys

EXAMPLE = """criterion,weight,Option A,Option B,Option C
cost,0.4,3,5,4
quality,0.3,5,3,4
speed,0.2,4,4,2
risk,0.1,3,4,5
"""


def load(text):
    rows = list(csv.reader(io.StringIO(text)))
    header = rows[0]
    options = header[2:]
    crit = []
    for r in rows[1:]:
        if not r or not r[0].strip():
            continue
        crit.append((r[0], float(r[1]), [float(x) for x in r[2:]]))
    return options, crit


def scores(options, crit, weights=None):
    ws = weights or [c[1] for c in crit]
    total = sum(ws)
    ws = [w / total for w in ws]
    return [sum(w * c[2][i] for w, c in zip(ws, crit)) for i in range(len(options))]


def report(options, crit):
    tw = sum(c[1] for c in crit)
    out = []
    if abs(tw - 1) > 1e-6:
        out.append(f"Note: weights sum to {tw:g}; normalised to 1.")
    s = scores(options, crit)
    ranked = sorted(zip(options, s), key=lambda x: -x[1])
    out.append("Ranking:")
    for o, v in ranked:
        out.append(f"  {o:20} {v:.2f}")
    top = max(range(len(crit)), key=lambda i: crit[i][1])
    winner = ranked[0][0]
    for delta in (-0.1, 0.1):
        ws = [c[1] for c in crit]
        ws[top] = max(0.0, ws[top] + delta)
        s2 = scores(options, crit, ws)
        w2 = options[max(range(len(options)), key=lambda i: s2[i])]
        flag = "same winner" if w2 == winner else f"WINNER CHANGES to {w2}"
        out.append(f"Sensitivity: '{crit[top][0]}' weight {delta:+.1f} -> {flag}")
    return winner, "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__ + "\n\nCSV columns: criterion,weight,<option1>,<option2>,...")
    ap.add_argument("csv", nargs="?", help="CSV file (use --example to print a template)")
    ap.add_argument("--example", action="store_true", help="print an example CSV")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.example:
        print(EXAMPLE); return
    if a.selftest:
        o, c = load(EXAMPLE)
        s = scores(o, c)
        assert abs(s[0] - 3.8) < 1e-9 and abs(s[1] - 4.1) < 1e-9 and abs(s[2] - 3.7) < 1e-9
        w, _ = report(o, c)
        assert w == "Option B"
        print("selftest ok: Option B wins with 4.10"); return
    if not a.csv:
        ap.error("give a CSV file, --example or --selftest")
    o, c = load(open(a.csv, encoding="utf-8").read())
    print(report(o, c)[1])


if __name__ == "__main__":
    main()
