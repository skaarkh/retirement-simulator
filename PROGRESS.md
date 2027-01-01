# Progress Log

## Where we are
**Stage 1: Frame the problem** (in progress). Stage 0 complete.

**Next task (Sat 2 Jan):** Task 1.2, look up the first four parameters and record them in `ASSUMPTIONS.md` (template created; Ian chose to do this first). Then confirm the base member in the README, decide between nominal and real dollars, and give the 30-second pitch.

## Schedule: finish by 21 January 2027
Agreed 2027-01-01 (replaces the 3.5-hour plan). 5 hours a day, 6 days a week, Fridays off: 18 working days, 90 hours. 22-31 January is buffer before the original 31 January goal.

Daily timetable, block by block: https://docs.google.com/document/d/1LNqeJZs40-3-ezafzCVDpxiC3pSQn_GG1xXTZNwEoJw/edit

**Each day:** recall 20 min, core work 1.5 h, core work 1.5 h, lighter work 1.5 h, explain and commit 10 min. New Python stays inside the two core blocks.

| Dates | Stage | Done when |
|---|---|---|
| Sat 2 Jan | 1. Frame the problem | README confirmed, nominal vs real decided, `ASSUMPTIONS.md` started, pitch in Ian's own words |
| Sun 3 - Mon 4 | 2. Deterministic projection | Tests pass, roughly matches Moneysmart |
| Tue 5 | 3. Taxes and fees | One-year hand calculation matches |
| Wed 6 - Thu 7 | 4. Monte Carlo returns | Zero volatility reproduces Stage 2, fan chart works |
| Sat 9 - Sun 10 | 5. Stochastic inflation | Simulated statistics match the assumptions |
| Mon 11 - Tue 12 (first half) | 6. Random lifespan | Life expectancy approximately matches the table |
| Tue 12 - Sat 16 (first half) | 7. Drawdown and Age Pension | Matches official worked examples |
| Sat 16 - Mon 18 | 8. Analysis | 3 findings, each with a chart and a "so what" |
| Mon 18 - Tue 19 | 9. Streamlit app | Public link works |
| Wed 20 - Thu 21 | 10. README, write-up, mock interview | Everything pushed and polished |

**Progress checks**
- Mon 4 Jan: if Stage 2 isn't finished, re-plan straight away.
- Thu 7 Jan: if Ian can't rewrite the previous day's code from a blank file, drop back to 3.5 hours a day and aim for 31 January.
- Thu 14 Jan: if the Age Pension tests aren't written and mostly passing, use the buffer days, then start cutting scope.

**Cut in this order if behind:** guardrails strategy, then percentage-of-balance drawdown, then app polish. Never cut the checkpoints or explaining the code back.

**Learning rules**
- Try for 15 minutes before asking for a hint.
- Don't start a new task until the last one can be explained.
- When careless errors start, stop new material and switch to the lighter block.

**Updating the timetable (Claude does this)**
- At "wrap up", and again at the start of the next session if it was missed: set each block's status, then fill in the next working day's "Recap" and "Weaknesses" lines from the session log.
- Aim the next day's recall block at the latest weakness, and move unfinished work forward.

**If switching to the home PC in January,** do it on a Friday and allow 1-2 hours.

## Environment
- Python version: **3.13.2** (install the same version on the home PC)
- OS on this machine: Windows 10
- Virtual environment: `.venv/` (not committed; rebuild with `python -m venv .venv`, then `pip install -r requirements.txt`)

## Stage 0 checklist
- [x] Python, git, GitHub repo and `.venv` set up
- [x] `.gitignore` and `requirements.txt` created
- [x] `hello.py` runs inside the venv
- [x] First commit pushed to GitHub
- [x] A notebook runs inside the venv
- [x] Python basics: functions, lists, loops, if/else, f-strings, imports, numpy arrays
- [x] Python basics: dicts
- [x] Checkpoint questions answered

## Session log
### 2026-12-28
- Created this file. It was missing, so the checklist was reconstructed from the repo and its one commit (2026-11-26).

### 2026-12-29
- Task 0.1 done: `final_balance` loops year by year. Checked: three rates give 108.98, no rates give 100.
- Learned: `"".split(",")` gives `[""]`, so check for empty text before converting; save a notebook before checking or committing it.

### 2026-12-31
- Task 0.2 done: `project_member` takes a dict and adds contributions at the end of each year. Checked: 118, 114, 96 and 74 for the four test members.
- Worked through why the order of returns matters once there are withdrawals or contributions; started `INTERVIEW_NOTES.md`.
- Learned: adding the contribution before the return gives it an extra year of growth (117.6 instead of 118 for member 1).

### 2027-01-01
- Drafted the README Problem section (Claude wrote the final version from Ian's draft, at Ian's request).
- Compared ruin with income shortfall, and why the spending target must rise with inflation.
- To revisit: the 30-second pitch in Ian's own words (Ian asked for a sample instead), and the strengths and weaknesses of ruin as a measure.

## Decisions
- Ruin = super balance reaches zero while the member is alive, even if they still get the Age Pension. (Confirmed by Ian, 2027-01-01.)
- The finished project also offers a second measure, income shortfall: total income including the Age Pension falls below the spending target. Build it in Stages 7-8 and make it an option in the Stage 9 app.

Proposed in the README, to be confirmed by Ian:
- Base member is a single homeowner, aged 39, retiring at 65 (two years before Age Pension age).
- All outputs run forwards from inputs to outcomes.

## Open questions
- Contribution timing: which annual-step convention (start, middle or end of year) best matches how super is really paid? Decide in Stage 2; check the current payment rules on ato.gov.au.

## Extensions (parked until the core is finished)
- Couples
- Transfer balance cap
- Voluntary contribution strategies
- Annuities and lifetime income products
- Bootstrapping historical returns
- Monthly time steps
- Solve backwards: the retirement age or contribution needed to reach a target balance
