"""Compares our solutions with the author's stored ones and with the paper (28 November 2021). Solves nothing.
Usage: python3 -I compare.py <author's repository> <run/author> <run/far> <out folder>"""
import sys, re, numpy as np
from scipy.io import loadmat
repo, ra, rf, out = sys.argv[1:5]
par, init, figs = [loadmat(f"{repo}/input/{n}.mat") for n in ("par", "init", "figs")]
T = int(figs['tEval'][0, 0]) - 1                      # 2019
OCC = ["other", "production", "tech"]; SEC = ["manufacturing", "services"]

def load(p):
    m = loadmat(p); g = {k: m[k] for k in ("wages", "cpi", "supplySkills")}
    g["F"] = m["frm"]["density"][0, 0]; g["W"] = m["wrk"]["density"][0, 0]; g["v"] = m["wrk"]["v"][0, 0]
    return g

def numbers(g):
    """The quantities of out_robot.m, written again in Python, from one solution of experiment 1."""
    wr = g["wages"] / g["cpi"][:, None, None, :]
    w = g["W"][0, ..., T].sum((0, 1, 2)); a = (wr[:, :3, :, T] * w).sum((1, 2))
    gap = 100 * np.log(wr[0, :3, :, T] / wr[1, :3, :, T]); S = g["supplySkills"]
    sh = 100 * (S[0, ..., T] - S[1, ..., T]) / (S[0, ..., T] - S[0, ..., 0])
    n = 40; b = 0.96; fac = (1 - b) / (1 - b ** (n - np.arange(n)))
    cv = np.nan_to_num((g["v"][0, ..., T] - g["v"][1, ..., T]) * fac[None, :, None, None, None]) * 100
    other = [gap[0, 0], gap[0, 1], gap[1, 1], gap[2, 1]]
    return {"average real wage effect in 2019, percent": 100 * np.log(a[0] / a[1]),
            "production workers, manufacturing": gap[1, 0], "tech workers, manufacturing": gap[2, 0],
            "other four groups, lowest": min(other), "other four groups, highest": max(other),
            "share of the fall in production employment, percent": sh[1, 0],
            "share of the rise in tech employment, percent": sh[2, 0],
            "adopters in 2018, Baseline, percent (printed: the survey's share, to which the adoption cost was fitted)": 100 * g["F"][0, :, 1, 28].sum(),
            "adopters in 2029, Baseline, percent": 100 * g["F"][0, :, 1, 39].sum(),
            "average welfare effect in 2019, percent (our weights: Baseline 2019)": (cv * g["W"][0, ..., T]).sum()}

def gaps(a, b):
    r = []
    for k in (0, 1):
        r.append((np.abs(np.log(a["wages"][k] / b["wages"][k])).max(), np.abs(a["F"][k] - b["F"][k]).max(),
                  np.abs(a["W"][k] - b["W"][k]).max()))
    return r

def table(p):
    return [[float(x) for x in re.findall(r"& (-?[\d.]+)", l)] for l in open(p) if re.search(r"& -?\d", l)]

st, au, fa = load(f"{repo}/output/geq_NoRobots.mat"), load(f"{ra}/output/geq_NoRobots.mat"), load(f"{rf}/output/geq_NoRobots.mat")
printed = [(0.82, "33"), (-5.4, "32"), (3.3, "32"), (0.4, "32"), (1.3, "32"), (26, "36"), (8, "36"), (31, "50"), (58, "39"), (0.85, "35")]
N = [numbers(x) for x in (au, fa, st)]
rows = [(k, N[0][k], N[1][k], N[2][k], p, pg) for k, (p, pg) in zip(N[0], printed)]
for f, p in (("TaxTemp", 50), ("TaxPerm", 53)):
    o, s = load(f"{ra}/output/geq_{f}.mat"), load(f"{repo}/output/geq_{f}.mat")
    rows.append((f"adopters in 2029, {f}, percent", 100 * o["F"][1, :, 1, 39].sum(), None, 100 * s["F"][1, :, 1, 39].sum(), p, "38, 39"))
    globals()[f] = gaps(o, s)
name = ["workers", "workers in 2019", "manufacturing production", "future workers", "tax revenues", "mechanical effect", "behavioral effect", "profits"]
tp = [(-.88, -.93), (-.47, -.35), (.02, .01), (-.40, -.58), (10.30, 29.50), (16.74, 32.66), (-6.44, -3.16), (-13.64, -31.09)]
to, ts = [table(f"{x}/output/geq_TaxTemp_TaxPerm_incidenceTab.tex") for x in (ra, repo)]
for i, n in enumerate(name):
    for j, t in enumerate(("temporary", "permanent")):
        rows.append((f"Table 4, {n}, {t} tax", to[i][j], None, ts[i][j], tp[i][j], "40"))

def ok(x, p):
    d = max(len(str(p).split(".")[1]) if "." in str(p) else 0, 0)
    return "yes" if abs(x / p - 1) <= .04 or round(x, d) == p else "no"
with open(f"{out}/pairs.tsv", "w") as f:
    f.write("quantity\tours, author's start\tours, far start\tgap to the author's stored solution\tprinted\tPDF page\tours within 4 percent or the printed digits\n")
    for q, a, b, s, p, pg in rows:
        f.write(f"{q}\t{a:.4f}\t{'' if b is None else format(b, '.4f')}\t{abs(a - s):.0e}\t{p}\t{pg}\t{ok(a, p)}\n")
m = "average real wage effect in 2019, percent"
def rule(x): return abs(x / .82 - 1) <= .04 and round(x, 2) == .82
L = []
def say(c, t): L.append(("PASS " if c else "MISS ") + t)
A, B, S = (n[m] for n in N)
say(rule(A), f"deciding number, author's start: {A:.4f} against +0.82 printed (within 4 percent and rounds to 0.82)")
say(rule(B), f"deciding number, far start: {B:.4f} against +0.82 printed (same rule)")
say(abs(A - S) <= .005, f"deciding number, {A:.6f}, against the author's stored solution: gap {abs(A - S):.0e}")
for lab, g, lim in (("author's start", gaps(au, st), .001), ("far start", gaps(fa, st), .005), ("temporary tax", TaxTemp, .001), ("permanent tax", TaxPerm, .001)):
    for k, r in enumerate(("Baseline", "counterfactual")):
        say(g[k][0] <= lim, f"wage paths against the stored ones, {lab}, {r}: largest log gap {g[k][0]:.1e} (limit {lim}); largest gap of a firm cell {g[k][1]:.1e}, of a worker cell {g[k][2]:.1e}")
say(all(x == y for a, b in zip(to, ts) for x, y in zip(a, b)), "Table 4: all 16 values equal the author's stored table")
n = sum(ok(r[1], r[4]) == "yes" for r in rows); L.append(f"INFO {n} of {len(rows)} printed numbers within 4 percent or the printed digits; the others: " + "; ".join(f"{r[0]} {r[1]:.2f} against {r[4]}" for r in rows if ok(r[1], r[4]) == "no"))
late = "; ".join(f"{r[0]} {r[1]:.2f} against {r[4]}" for r in rows if ok(r[1], r[4]) == "yes" and round(r[1], len(str(r[4]).split(".")[1]) if "." in str(r[4]) else 0) != r[4])
L.append("INFO within 4 percent but not to the printed digits: " + late)
b, x = au["F"][0, :, 1].sum(0), {f: load(f"{ra}/output/geq_{f}.mat")["F"][1, :, 1].sum(0) for f in ("TaxTemp", "TaxPerm")}
for y in (2029, 2030):
    L.append(f"INFO adopters in model year {y}, percent, no tax, temporary, permanent: " + ", ".join(f"{100 * q[y - 1990]:.1f}" for q in (b, x["TaxTemp"], x["TaxPerm"])) + " (the text prints 58, 50 and 53 for 2029)")
open(f"{out}/checks.txt", "w").write("\n".join(L) + "\n"); print("\n".join(L))
