import os
from flask import Flask, request, render_template, request, redirect, url_for, flash, make_response
from werkzeug.utils import secure_filename
from forms import RegistrationForm

app = Flask(__name__)

app.config["SECRET_KEY"] = "replace-with-a-secure-random-secret"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def home():
    return render_template(
        "home.html", 
        username="John",
        role="Python Full Stack Developer"
    )

@app.route("/about")
def about_page():
    return "This is an About Page of Flask App...."

@app.route("/dashboard")
def dashboard_page():
    user = {
        "name":"John",
        "is_admin":True
    }

    tasks = [
        {"title": "Learn Flask", "status": "COMPLETED"},
        {"title": "Practice Jinja2", "status": "PENDING"},
        {"title": "Build Flask Project", "status": "IN_PROGRESS"}
    ]

    return render_template(
        "dashboard.html", user=user, tasks=tasks
    )

@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        name = request.form.get("name", "").strip()

        if not name:
            flash("Please enter your name.", "error")
            return redirect(url_for("contact"))

        flash("Form submitted successfully!", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")

@app.route("/tasks")
def tasks():
    task_list = [
        "Learn Flask",
        "Do Practical on Flask concept",
        "Revise whole learning"
    ]

    return render_template("tasks.html", tasks=task_list)

@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegistrationForm()

    if form.validate_on_submit():
        username = form.username.data
        email = form.email.data

        return f"Welcome {username}! Registration successful."
    return render_template("register.html", form=form)

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files.get("document")

        if file is None or file.filename == "":
            return "No file selected."

        filename = secure_filename(file.filename)

        if not filename:
            return "Invalid filename."
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)
        file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        return "File uploaded successfully!"

    return """
        <form method="POST" enctype="multipart/form-data">
            <input type="file" name="document">
            <button type="submit">Upload</button>
        </form>
    """

# HTTP Methods

@app.route("/tasks", methods=["GET", "POST"])   # Multiple HTTP method
def get_tasks():
    if request.method == "GET":
        return {"message":"Displaying all tasks...."}
    elif request.method == "POST":
        return {"message":"Creating new tasks...."}, 201

# @app.route("/tasks", methods=["POST"])
# def create_tasks():
#     return "Creating a new task...."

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

# Request attributes
@app.route("/request-info")
def request_info():

    return {
        "method": request.method,
        "path": request.path,
        "url": request.url,
        "host": request.host
    }

# Response Object
@app.route("/custom-response")
def custom_response():
    response = make_response("This is a custom Flask response", 200)
    response.headers["X-App-Name"] = "Task Manager"
    return response

if __name__ == "__main__":
    app.run(debug=True)