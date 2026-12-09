"""A tiny task-list API used to practise CI/CD.

Run locally:  python -m app.main   then open http://127.0.0.1:5000/health
"""

from flask import Flask, jsonify, request
import os

def create_app() -> Flask:
    """Build a fresh app. Each call gets its own empty task list (handy for tests)."""
    app = Flask(__name__)
    tasks: list[dict] = []

    @app.get("/health")
    def health():
        # Used later (Week 8) by the pipeline to check a deployment is alive.
        return jsonify(status="ok")

    @app.get("/tasks")
    def list_tasks():
        return jsonify(tasks)

    @app.post("/tasks")
    def add_task():
        data = request.get_json(silent=True) or {}
        title = str(data.get("title", "")).strip()
        if not title:
            return jsonify(error="title is required"), 400
        task = {"id": len(tasks) + 1, "title": title, "done": False}
        tasks.append(task)
        return jsonify(task), 201

    @app.post("/tasks/<int:task_id>/done")
    def complete_task(task_id: int):
        for task in tasks:
            if task["id"] == task_id:
                task["done"] = True
                return jsonify(task)
        return jsonify(error="task not found"), 404

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
