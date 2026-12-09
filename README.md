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
