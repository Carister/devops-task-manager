from flask import Blueprint, jsonify, request

from app import db
from app.models import Task

main = Blueprint("main", __name__)

VALID_STATUSES = {"pending", "in_progress", "completed"}


@main.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the DevOps Task Manager API",
        "endpoints": {
            "list_tasks": "GET /tasks",
            "create_task": "POST /tasks",
            "get_task": "GET /tasks/<id>",
            "update_task": "PUT /tasks/<id>",
            "delete_task": "DELETE /tasks/<id>"
        }
    })


@main.route("/health", methods=["GET"])
def health():
    try:
        db.session.execute(db.text("SELECT 1"))
        return jsonify({"status": "healthy", "database": "connected"}), 200
    except Exception:
        db.session.rollback()
        return jsonify({"status": "unhealthy", "database": "disconnected"}), 503


@main.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = Task.query.order_by(Task.id.asc()).all()
    return jsonify([task.to_dict() for task in tasks]), 200


@main.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True) or {}

    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "A task title is required"}), 400

    if len(title.strip()) > 150:
        return jsonify({"error": "Title cannot exceed 150 characters"}), 400

    task = Task(
        title=title.strip(),
        description=data.get("description"),
        status="pending"
    )

    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201


@main.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = db.session.get(Task, task_id)

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    return jsonify(task.to_dict()), 200


@main.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = db.session.get(Task, task_id)

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json(silent=True) or {}

    if "title" in data:
        title = data["title"]
        if not isinstance(title, str) or not title.strip():
            return jsonify({"error": "Title cannot be empty"}), 400
        if len(title.strip()) > 150:
            return jsonify({"error": "Title cannot exceed 150 characters"}), 400
        task.title = title.strip()

    if "description" in data:
        task.description = data["description"]

    if "status" in data:
        if data["status"] not in VALID_STATUSES:
            return jsonify({"error": "Invalid task status"}), 400
        task.status = data["status"]

    db.session.commit()

    return jsonify(task.to_dict()), 200


@main.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = db.session.get(Task, task_id)

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": "Task deleted successfully"}), 200