# Improvement report: Robot Adoption and Labor Market Dynamics, run in free software

| | |
|---|---|
| Study | Robot Adoption and Labor Market Dynamics |
| Authors | Anders Humlum, 2021 |
| Version used | Working paper of 28 November 2021, https://andershumlum.com/s/humlumJMP.pdf. The project lead chose it on 23 December 2026, in place of the job market paper of 15 November 2019 |
| Census score before | 3 of 6: licensed software needed (Matlab); code and processed inputs public, Danish registers private |
| Census score after | 5 of 6: the model solves from its processed inputs and the main output matches. Marks: "the author's code in GNU Octave with our stand-ins", "processed inputs" |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6 (reading, plan, runs, this report; a second agent on the same model for the second check), under the census project's improvement protocol |
| Cost | 13.79 dollars at API list prices: 6.69 for the searches, the code and its checks and 7.10 for the second check and this repository |

## 1. Summary
The author published the model for Matlab, which needs a paid licence. This work adds small replacement functions and a driver, so that
the author's own unchanged files run in GNU Octave, which is free. The model solves, and robots raise average real wages in 2019 by 0.8221
percent. The paper prints +0.82.

| Average real wage effect in 2019 | Percent |
|---|---|
| Printed, title of Figure 5 (PDF page 33) | +0.82 |
| Solved here, from the author's starting values | 0.822068 |
| Solved here, from a far start | 0.8221 |
| At the author's starting values, nothing solved | 0.8630 |

## 2. What the authors published
- The paper, and a repository it names in footnotes 13 and 17: https://github.com/humlum/robot_ge. Used here at commit
  8b27d56510bd6c26803094687c33c14dd06be50d of 4 December 2021, the last one. It holds ten Matlab files, the processed inputs with a
  codebook, and the solved results.
- **It states no licence.** So this repository holds none of its files. `run_all.sh` fetches them and checks their sha256.
- Not published: the register data, and the code that turns them into the inputs. `table2latex`, which writes Table 4, is called and not
  included.
- Places looked at on 23 December 2026: the author's site and this repository. No wider search was made, because the paper itself
  points to the repository.

## 3. What was improved
- `standins/`: `eulergamma` is the only replacement the solver needs. It returns Euler's constant, which Matlab keeps in a paid toolbox.
  `table` and `table2latex` write Table 4.
- `standins/report/`: `figure`, `legend`, `get`, `print`, `bar`, `plot` and `round`. They are used only after the model is solved, when the
  author's two reporting scripts run. The author's figures are not drawn.
- `code/drive.m`: sets the experiment and the starting values and calls the author's scripts. It takes the place of the author's `master.m`,
  which solves one of the three experiments.
- `code/compare.py`: compares our solutions with the stored ones and with the paper.
- `second_check/independent.py`: the computation of the second check, described in section 4.

## 4. How it was checked
The number that decides and the rules were written before the first run, and after the author's stored results had been read. One agent
of the census project built this work. A second agent, who had not built it, checked it on the same day. The whole chain was run four
times, three of them from a clean folder with the author's files fetched again. All four gave the same results.

- **The main number: passed.** The rule was: within 4 percent of 0.82, and rounding to 0.82. The second part is there because average
  welfare, +0.85, lies inside the 4 percent band. The author's own script prints 0.8221 from our solution.
- **The model was solved, not read: passed.** The runs start from a copy with an empty results folder, and the solver opens only files of
  `input/`. In the second check the author's stored results were moved away before the solve, and the operating system refused Octave any
  read of the folders that held them. The solver meets the author's own tolerances in 41 rounds for the economy with robots and 30 for
  the economy without. The author's limit is 60.
- **An independent computation: passed.** The second agent wrote the prices, the demand and the market clearing again in Python, with none
  of the author's functions (`second_check/independent.py`). They give 0.8221 from our solution, and wages clear the six labor markets in every year after 1990 within 0.01 percent.
- **Our wage paths against the stored ones, author's start: passed.** The largest gap over all wages and years is below 1e-15, in all three
  experiments. The same steps from the same start give the same result in both programs.
- **A far start: passed.** The author's start for the economy with robots is already close to the solution (0.2 percent), because it
  is the calibration. So the model was also solved from wages that keep their ratios of 1990 and from the firms and workers of 1990. This start
  is up to 22 percent away. It reaches the same average, and wages within 0.005 percent.
- **The other printed numbers: 27 of 28 agree** within 4 percent or to the printed digits (`out/pairs.tsv`), all 16 of Table 4 among them.
  Our Table 4 is the same file as the author's. One of the 28 is not a model result in the paper: the 31 percent of firms with robots in
  2018 comes from the author's survey, and the model's adoption cost was fitted to it.
- **Three numbers of the text differ from the solution.** The text gives the manufacturers with robots by 2029 as 58 percent with no tax,
  50 with the temporary tax and 53 with the permanent one (PDF pages 38 and 39). Here they are 56.2, 47.5 and 51.4 in the model year 2029,
  and the author's stored solution holds the same values. The second misses the 4 percent rule. The other two pass it, but not to the
  printed digits. In the model year 2030 the solution gives 58.4, 50.1 and 53.2, which round to the three numbers of the text. The
  paper does not say how the text's numbers were read off.
- **The replacement functions: passed**, on Euler's constant from its definition, and on the author's own Table 4 read and written back.

| | Here | Printed |
|---|---|---|
| Production workers in manufacturing, real wage | -5.36 | -5.4 |
| Tech workers in manufacturing, real wage | 3.30 | 3.3 |
| Other four groups, lowest and highest | 0.39, 1.26 | 0.4, 1.3 |
| Robots' share of the fall in production employment | 26.1 | 26 |
| Robots' share of the rise in tech employment | 7.8 | 8 |
| Adopters in 2029: no tax, temporary, permanent | 56.2, 47.5, 51.4 | 58, 50, 53 |
| Average welfare | 0.85 | 0.85 |

## 5. What it does not do
- It does not estimate anything. The parameters and the calibrated paths are taken from the author's files. The registers behind them are
  private, so level 6 is out of reach.
- It does not test the model or its assumptions. It shows that the published code and inputs give the published number.
- It does not reproduce the 2019 paper, which prints +0.76. The repository holds the inputs of 2021.
- It does not redraw the figures. It does not run the extensions with robot depreciation, with fixed labor supply, or with the effect on
  competitors (Figures OA5 and OA2, Table OA2).

## 6. Choices the paper does not state
`out/choices.tsv` lists them. The two that matter: the weights of the average wage effect are not in the paper and come from the author's
code (employment in 2019 in the economy with robots), and the number that decides is the one with the most digits, +0.82.

## 7. How to get the data
- The model's inputs: in the author's repository, fetched by `run_all.sh`.
- The registers (firms, workers, customs, the robot survey of 2018): Statistics Denmark. The paper gives no access conditions. Not obtained.

## 8. How to run it
From the folder `improved/`. GNU Octave 10.3.0 with gnuplot, Python 3 with NumPy and SciPy, bash, curl and unzip. Less than 1 GB of memory.

    OCTAVE="octave-cli --norc" ./run_all.sh

It takes about 17 minutes with four processes at once. The author's files are fetched, and none of them is changed.

## 9. Files
- `improved/run_all.sh`, `improved/code/`, `improved/standins/`, `improved/tests/`, `improved/second_check/`, `improved/out/`: ours. The table in
  `improved/README.md` says what each file is.
- None of the author's files, inputs or results is here, because the repository states no licence. `run_all.sh` fetches them.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. The rules for a match stated in this file are those in force when it was written (within 4 percent, and in some cases rounding to the printed digits). Under the new rule the level of this study, 5 of 6, does not change.
