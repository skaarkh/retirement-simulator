# Progress Log

## Where we are
**Stage 1: Frame the problem** (in progress). Stage 0 complete.

**Next task (Sat 2 Jan):** Confirm the base member in the README, then decide between nominal and real dollars. After that, start `ASSUMPTIONS.md` and give the 30-second pitch.

## Schedule: finish by 31 January 2027
Agreed 2027-01-01. About 3.5 hours a day, 6 days a week, Fridays off (the only buffer). Estimate: about 90 hours (range 70-110).

| Dates | Stage | Done when |
|---|---|---|
| Sat 2 Jan | 1. Frame the problem | README confirmed, nominal vs real decided, `ASSUMPTIONS.md` started, pitch in Ian's own words |
| Sun 3 - Mon 4 | 2. Deterministic projection | Tests pass, roughly matches Moneysmart |
| Tue 5 - Wed 6 (first half) | 3. Taxes and fees | One-year hand calculation matches |
| Wed 6 - Sun 10 (first half) | 4. Monte Carlo returns | Zero volatility reproduces Stage 2, fan chart works |
| Sun 10 - Tue 12 | 5. Stochastic inflation | Simulated statistics match the assumptions |
| Wed 13 - Thu 14 | 6. Random lifespan | Life expectancy approximately matches the table |
| Sat 16 - Tue 19 | 7. Drawdown and Age Pension | Matches official worked examples |
| Wed 20 - Sun 24 | 8. Analysis | 3 findings, each with a chart and a "so what" |
| Mon 25 - Tue 26 | 9. Streamlit app | Public link works |
| Wed 27 - Sun 31 | 10. README, write-up, mock interview | Everything pushed and polished |

**Progress checks**
- Mon 4 Jan: if Stage 2 isn't finished, re-plan straight away.
- Thu 14 Jan: if Stage 6 isn't finished, start cutting scope.

**Cut in this order if behind:** guardrails strategy, then percentage-of-balance drawdown, then app polish. Never cut the checkpoints or explaining the code back.

**Protecting the schedule**
- Look up the next stage's parameters in spare moments, especially the Age Pension rules before 16 January.
- If switching to the home PC in January, do it on a Friday and allow 1-2 hours.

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
