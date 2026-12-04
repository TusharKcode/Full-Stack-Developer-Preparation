from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Flask! Welcome to my first application"

@app.route("/about")
def about_page():
    return "This is an About Page of Flask App...."

@app.route("/dashboard")
def dashboard_page():
    return "This is a Dashboard Page of Flask App...."

@app.route("/contact")
def contact_page():
    return "This is a Contact Page of Flask App...."

# HTTP Methods

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return "Displaying all tasks...."

@app.route("/tasks", methods=["POST"])
def create_tasks():
    return "Creating a new task...."

@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_tasks(task_id):
    return f"Updating task..{task_id}"

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_tasks(task_id):
    return f"Deleting task..{task_id}"

@app.route("/tasks/<task_id>")
def task_detail(task_id):
    return f"Task ID: {task_id}"

@app.route("/products")
def products():
    category = request.args.get("category", "all")
    sort = request.args.get("sort")
    return f"Category: {category}, Sort: {sort}"

@app.errorhandler(404)
def page_not_found(error):
    return "Sorry! Page not found.", 404

if __name__ == "__main__":
    app.run(debug=True)