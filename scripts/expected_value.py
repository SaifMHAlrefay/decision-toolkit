"""Expected value, best and worst case for options with probabilistic outcomes."""
import argparse, math


def parse(spec):
    name, rest = spec.split(":", 1)
    outs = []
    for part in rest.split(","):
        p, v = part.split(":")
        outs.append((float(p), float(v)))
    s = sum(p for p, _ in outs)
    if abs(s - 1) > 1e-6:
        raise SystemExit(f"{name}: probabilities sum to {s:g}, must be 1")
    return name, outs


def stats(outs):
    ev = sum(p * v for p, v in outs)
    sd = math.sqrt(sum(p * (v - ev) ** 2 for p, v in outs))
    return ev, sd, min(v for _, v in outs), max(v for _, v in outs)


def main():
    ap = argparse.ArgumentParser(description=__doc__ + '\n\nFormat: "Name:p1:value1,p2:value2"')
    ap.add_argument("options", nargs="*")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        _, outs = parse("A:0.6:10000,0.4:-2000")
        ev, sd, lo, hi = stats(outs)
        assert abs(ev - 5200) < 1e-9 and lo == -2000
        print("selftest ok: EV(A) = 5200"); return
    if not a.options:
        ap.error("give at least one option or --selftest")
    print(f"{'Option':12} {'EV':>12} {'Std dev':>10} {'Worst':>10} {'Best':>10}")
    for spec in a.options:
        n, outs = parse(spec)
        ev, sd, lo, hi = stats(outs)
        print(f"{n:12} {ev:12,.2f} {sd:10,.2f} {lo:10,.2f} {hi:10,.2f}")
    print("Higher EV is better on average; check the worst case is survivable.")


if __name__ == "__main__":
    main()
