# Progress Log

## Where we are
**Stage 0: Setup and Python foundations** (in progress)

**Next task:** Commit and push Task 0.2, then answer the two Stage 0 checkpoint questions (venv and requirements.txt; contribution timing). After that, start Stage 1.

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
- [ ] Checkpoint questions answered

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

## Decisions
- None yet.

## Open questions
- None yet.

## Extensions (parked until the core is finished)
- Couples
- Transfer balance cap
- Voluntary contribution strategies
- Annuities and lifetime income products
- Bootstrapping historical returns
- Monthly time steps
