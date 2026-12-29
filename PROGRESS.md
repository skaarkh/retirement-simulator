# Progress Log

## Where we are
**Stage 0: Setup and Python foundations** (in progress)

**Next task:** Commit and push Task 0.1, then answer the withdrawal question (does the order of returns matter with a $10 withdrawal each year, and why?).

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
- [ ] Python basics: dicts
- [ ] Checkpoint questions answered

## Session log
### 2026-12-28
- Created this file. It was missing, so the checklist was reconstructed from the repo and its one commit (2026-11-26).

### 2026-12-29
- Task 0.1 done: `final_balance` loops year by year. Checked: three rates give 108.98, no rates give 100.
- Learned: `"".split(",")` gives `[""]`, so check for empty text before converting; save a notebook before checking or committing it.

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
