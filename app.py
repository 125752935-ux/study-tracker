from flask import Flask, render_template, request, redirect, url_for, abort
import database
from validator import TaskValidator


def create_app(db_path="tasks.db"):
    app = Flask(__name__)
    database.init_db(db_path)
    validator = TaskValidator()

    @app.route("/")
    def index():
        tasks = database.list_tasks(db_path)
        return render_template("index.html", tasks=tasks)

    @app.route("/tasks/new", methods=["GET", "POST"])
    def new_task():
        if request.method == "POST":
            title = request.form.get("title", "")
            subject = request.form.get("subject", "")
            description = request.form.get("description", "")
            errors = validator.validate(title, subject, description)
            if errors:
                return render_template("create.html", errors=errors, form=request.form), 400
            task_id = database.create_task(db_path, title.strip(), subject.strip(), description.strip())
            return redirect(url_for("task_detail", task_id=task_id))
        return render_template("create.html", errors=[], form={})

    @app.route("/tasks/<int:task_id>")
    def task_detail(task_id):
        task = database.get_task(db_path, task_id)
        if task is None:
            abort(404)
        return render_template("detail.html", task=task)

    @app.errorhandler(404)
    def not_found(error):
        return render_template("404.html"), 404

    return app


if __name__ == "__main__":
    create_app().run(debug=True, port=5001)