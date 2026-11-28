# C Algorithmic Programming — P7 starter v1.0
Private repository only. No official answers, hidden tests or P6 assessment questions included. Catalog extracted from P8 v1.1 and checked against P5 IDs. P8 remains the human-readable syllabus; CSV is its machine-readable projection. Instructor-only data stays outside this repo.

## Getting started
Install Git, Python 3 and GCC or Clang. Linux/macOS: `python3` below; Windows WSL: same; MSYS2: use environment Python, GCC, sanitizer support may differ. Commands are executed from repository root.

```sh
python3 scripts/learn.py validate
python3 scripts/learn.py smoke --cc gcc
python3 scripts/learn.py list --week 1
python3 scripts/learn.py init HR-01 --mode program
# Write your own code and test files, then:
python3 scripts/learn.py test HR-01 --cc gcc
python3 scripts/learn.py test HR-01 --cc clang --sanitize
python3 scripts/learn.py ready HR-01 --cc gcc
python3 scripts/learn.py status
```
For a program, add pairs `tests/01.in`, `tests/01.out`, etc. Token comparison is the default; set `exact_output: true` in task.json for exact output (CRLF normalized). For a function task, choose `--mode function`, implement `solution.c` and write `tests/test.c` with `main` and assertions; no duplicate main. Add your own local harness for platform-defined types. For book exercises that are diagnostic or test design rather than executable code, choose `--mode review` and record evidence in README. `--compile-only` is not a task test pass. No tests means no test PASS. PE tests should use small independent examples, not the official answer; do not publish code, answers or datasets. For PE fixed-input programs, use a function harness or testable parameterized implementation and separately verify the numerical answer on PE.

After committing the implementation, record actual minutes and evidence (replace placeholders with real values):
```sh
python3 scripts/learn.py record HR-01 --status submitted --minutes 20 --evidence 'submission reference' --commit 'actual commit SHA'
```
Only instructor-confirmed review may set `verified` with a review reference. The ledger is a manual claim, not a trusted authorization mechanism. Instructor-approved PR/record controls final counts. `ready` means opt-in to CI, not accepted or verified. CI checks only ready tasks and reports skipped tasks; a green run with zero selected tasks is not proof of work. Avoid secrets, credentials, screenshots with personal data, and official answers in logs. Tests run code without a security sandbox; instructor must not execute untrusted student code directly on a personal computer. Hosted ephemeral runner with no secrets is preferred. CI currently does not run toolkit tests automatically and has no external-platform API integration.

## GitHub setup
Create an empty PRIVATE repo, invite the student/instructor as agreed, disable Actions write permissions, avoid repository secrets. Initial commit from this directory. On private GitHub Free repos branch protection may not be available; use PR review by convention and separate instructor evidence. Monitor Actions usage/budget. The workflow pins checkout v6.0.2 and uses Linux 24.04; verify actual hosted run after upload. `templates/` includes blank reports; instructor-only completed assessment records belong in separate storage.
