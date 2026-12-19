from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Build my first Python project", "done": False},
    {"id": 2, "title": "Learn Flask", "done": True},
    {"id": 3, "title": "Practice CSS", "done": False}
]

@app.route("/")
def home():
    completed = sum(task["done"] for task in tasks)
    total = len(tasks)
    return render_template(
        "index.html",
        tasks=tasks,
        completed=completed,
        total=total
    )

@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()

    if title:
        new_id = max([task["id"] for task in tasks], default=0) + 1
        tasks.append({
            "id": new_id,
            "title": title,
            "done": False
        })

    return redirect(url_for("home"))

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break

    return redirect(url_for("home"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    tasks[:] = [task for task in tasks if task["id"] != task_id]
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
