# Improvement of "Robot Adoption and Labor Market Dynamics" (Humlum, 2021)

Working paper of 28 November 2021, https://andershumlum.com/s/humlumJMP.pdf.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).**

This is one improvement made by the census of quantitative analyses of AI and the US economy. The author's programs need Matlab, which
needs a paid licence. Small replacement functions and a driver let the author's own unchanged files run in GNU Octave, which is free.

**Result.** The model solves. Robots raise average real wages in 2019 by 0.8221 percent; the paper prints +0.82 (Figure 5). The same result comes
from the author's starting values and from a far start. 27 of 28 printed numbers agree. The one that misses is the share of manufacturers
with robots in 2029 under a temporary tax: 47.5 percent here, 50 in the text. The report says more.

## Where to get the original materials

- **The paper**: the address above.
- **The author's code, inputs and solved results**: https://github.com/humlum/robot_ge, commit
  8b27d56510bd6c26803094687c33c14dd06be50d. That repository states no licence, so none of its files is copied here. `run_all.sh`
  fetches them and checks their sha256 (`code/author_files.sha256`).
- **The Danish registers** behind the inputs are held by Statistics Denmark and are not public.

## Running

GNU Octave 10.3.0 with gnuplot, Python 3 with NumPy and SciPy, bash, curl, unzip.

    OCTAVE="octave-cli --norc" ./run_all.sh                 # fetches the author's files
    OCTAVE="octave-cli --norc" ./run_all.sh <author's folder> # uses a copy you have, at the same commit

It takes about 17 minutes with four processes at once (measured on a 10-core laptop), and needs an empty place for `run/`: move an earlier
one away first. `SKIP_FAR=1` leaves out the second start and the comparison.

## Files

| Path | What it is |
|---|---|
| `run_all.sh` | the whole chain |
| `standins/` | `eulergamma.m`, the one function the solver needs; `table.m`, `table2latex.m`, for Table 4 |
| `standins/report/` | seven more, used only when the author's reporting scripts run; the author's figures are not drawn |
| `code/drive.m` | sets the experiment and the starting values, then calls the author's scripts |
| `code/start_effect.m` | what the main number would be with nothing solved |
| `code/compare.py` | our solutions against the author's stored ones and against the paper |
| `code/start_distance.py` | how far the author's starting values are from the stored solution |
| `second_check/independent.py` | prices, demand and market clearing written again in Python, for the second check |
| `tests/test_standins.m` | tests of the replacement functions |
| `out/checks.txt`, `out/pairs.tsv` | each check and each pair of numbers |
| `out/second_check.txt` | result of the second check |
| `out/choices.tsv` | choices made |
