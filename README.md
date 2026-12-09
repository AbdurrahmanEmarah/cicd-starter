# CI/CD starter: Task List API

A tiny Flask API you'll grow a CI/CD pipeline around over 12 weeks.

| Endpoint | What it does |
|---|---|
| `GET /health` | Returns `{"status": "ok"}` |
| `GET /tasks` | Lists tasks |
| `POST /tasks` with `{"title": "..."}` | Adds a task |
| `POST /tasks/<id>/done` | Marks a task done |

## Run it locally (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python -m app.main
```

Then open http://127.0.0.1:5000/health

## Week 1 checklist

- [ ] Tests pass locally (`pytest -v`)
- [ ] Create an empty GitHub repo and push this folder to it
- [ ] Open the **Actions** tab and watch the CI run turn green ✔
- [ ] Break a test on purpose, push, and watch it turn red ❌
- [ ] Fix it, push again, green ✔
- [ ] Open a pull request and see the check appear on it
- [ ] Read `.github/workflows/ci.yml` and explain each line in your own words

## Week 2 checklist: quality gates

Run the same checks as CI before you push:

```powershell
ruff check .
ruff format --check .
pytest
```

(`ruff format .` and `ruff check --fix .` fix most problems automatically.)

- [ ] Push the Week 2 changes; see **two** parallel jobs (`lint`, `test`) in Actions
- [ ] Turn on branch protection: **Settings → Rules → Rulesets → New branch ruleset**
  - Target: default branch (`main`)
  - ✔ Require a pull request before merging
  - ✔ Require status checks to pass → add `lint` and `test`
  - ✔ Block force pushes
- [ ] Experiment 1 (lint): on a branch, add `import os` to the top of `app/main.py`, open a PR → `lint` fails, merge is blocked
- [ ] Experiment 2 (coverage): coverage is 100% today, so in `pyproject.toml` change `--cov-fail-under=80` to `100`, then add a new endpoint (e.g. `DELETE /tasks/<id>`) *without* a test → `test` fails. Write the test to make it pass.
- [ ] Fix both, see the PR turn green, merge it

## Week 3 checklist: speed and scale

- [ ] Before pushing, note how long the last `main` run took (Actions tab → latest run → total duration)
- [ ] Push the `week-3-speed` branch and open a PR; you should see 5 checks: `lint`, `test (3.11)`, `test (3.12)`, `test (3.13)`, `ci-passed`
- [ ] **Update the ruleset**: required checks `lint` + `test` → replace with just `ci-passed` (the old `test` check no longer exists, so the PR would wait for it forever)
- [ ] Cache: re-run the workflow (Re-run all jobs) and compare the "setup-python" step: first run says *cache not found*, second says *cache restored*
- [ ] Artifacts: on the run's summary page, scroll to **Artifacts**, download `coverage-3.12`, open `index.html`
- [ ] Concurrency: push two commits quickly to the PR; the first run gets *cancelled*
- [ ] Experiment: make one test fail only on 3.11 (e.g. `assert sys.version_info >= (3, 12)`) → see `fail-fast: false` let the others finish, and `ci-passed` turn red
- [ ] Revert the experiment, merge the PR
