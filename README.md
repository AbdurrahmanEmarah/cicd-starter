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
