import os

from flask import Flask, jsonify, render_template, request


def create_app():
    app = Flask(__name__)

    todos = []
    next_id = 1

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    @app.get("/version")
    def version():
        return jsonify({"version": os.getenv("APP_VERSION", "v1")}), 200

    @app.get("/todos")
    def get_todos():
        return jsonify(todos), 200

    @app.post("/todos")
    def add_todo():
        nonlocal next_id

        data = request.get_json(silent=True) or {}
        title = data.get("title")

        if not isinstance(title, str) or not title.strip():
            return jsonify({"error": "title is required"}), 400

        todo = {
            "id": next_id,
            "title": title.strip(),
            "done": False,
        }
        todos.append(todo)
        next_id += 1

        return jsonify(todo), 201

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)
