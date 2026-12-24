from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.task import Task

task_bp = Blueprint("tasks", __name__)

# CREATE
@task_bp.route("/tasks", methods=["POST"])
def create_task():

    data = request.get_json()
    if not data or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    task = Task(
        title=data["title"],
        description=data.get("description")
    )
    db.session.add(task)
    db.session.commit()

    return jsonify({
        "message": "Task created successfully",
        "id": task.id
    }), 201

# READ
@task_bp.route("/tasks", methods=["GET"])
def get_tasks():

    tasks = db.session.execute(
        db.select(Task)
    ).scalars().all()
    return jsonify([
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status
        }
        for task in tasks
    ])

# UPDATE
@task_bp.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):

    task = db.session.get(Task, task_id)

    if not task:
        return jsonify({"error": "Task not found"}), 404
    data = request.get_json() or {}

    if "title" in data:
        task.title = data["title"]
    if "description" in data:
        task.description = data["description"]
    if "status" in data:
        task.status = data["status"]
    db.session.commit()
    return jsonify({"message": "Task updated successfully"})

# DELETE
@task_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    task = db.session.get(Task, task_id)

    if not task:
        return jsonify({"error": "Task not found"}), 404
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "Task deleted successfully"})