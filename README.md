# Improvement of "Robot Adoption and Labor Market Dynamics" (Humlum, 2021)

Working paper of 28 November 2021, https://andershumlum.com/s/humlumJMP.pdf.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy. The author's programs need
Matlab, which needs a paid licence. Small replacement functions and a driver let the author's own unchanged files run in GNU Octave,
which is free. It is not the author's code. Everything is in `improved/`. It holds none of the author's materials.

**Result.** The model solves. Robots raise average real wages in Denmark in 2019 by 0.8221 percent; the paper prints +0.82 (title of
Figure 5). The registers behind the model's inputs are private, so the estimation is not run again.

## Where to get the original materials

- **The paper**: the address above.
- **The author's code, processed inputs and solved results**: https://github.com/humlum/robot_ge, commit
  8b27d56510bd6c26803094687c33c14dd06be50d. The repository states no licence, so none of its files is here. `run_all.sh` fetches them.
- **The registers** (firms, workers, customs, the robot survey of 2018): held by Statistics Denmark, not public.

## Running

GNU Octave 10.3.0 with gnuplot, Python 3 with NumPy and SciPy, bash, curl and unzip. From the folder `improved/`:

    ./run_all.sh

It takes about 17 minutes with four processes at once. The author's files go to `package/` and the solutions to `run/`. Both are in
`.gitignore` and are not published. More is in [improved/README.md](improved/README.md).
