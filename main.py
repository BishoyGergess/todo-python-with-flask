import argparse
import json
import os
from typing import List

try:
    from flask import Flask, render_template, request, redirect, url_for
except Exception:
    Flask = None  # type: ignore

TASKS_FILE = "tasks.json"
tasks: List[str] = []


def load_tasks():
    global tasks
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, "r", encoding="utf-8") as f:
                tasks = json.load(f)
        except Exception:
            tasks = []
    else:
        tasks = []


def save_tasks():
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def add_task(task: str):
    tasks.append(task)
    save_tasks()


def list_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("Tasks:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task}")


def remove_task(task_number: int):
    if 0 < task_number <= len(tasks):
        removed_task = tasks.pop(task_number - 1)
        save_tasks()
        print(f'Task "{removed_task}" removed.')
    else:
        print("Invalid task number.")


def edit_task(task_number: int, new_task: str):
    if 0 < task_number <= len(tasks):
        tasks[task_number - 1] = new_task
        save_tasks()
        print(f'Task number {task_number} updated to "{new_task}".')
    else:
        print("Invalid task number.")


def create_app():
    if Flask is None:
        raise RuntimeError("Flask is not installed. Install dependencies from requirements.txt")
    app = Flask(__name__)

    @app.route("/", methods=["GET"])
    def index():
        load_tasks()
        return render_template("index.html", tasks=tasks)

    @app.route("/add", methods=["POST"])
    def add():
        load_tasks()
        task = request.form.get("task", "").strip()
        if task:
            add_task(task)
        return redirect(url_for("index"))

    @app.route("/remove/<int:task_id>", methods=["POST"])
    def remove(task_id: int):
        load_tasks()
        remove_task(task_id)
        return redirect(url_for("index"))

    @app.route("/edit/<int:task_id>", methods=["POST"])
    def edit(task_id: int):
        load_tasks()
        new_task = request.form.get("new_task", "").strip()
        if new_task:
            edit_task(task_id, new_task)
        return redirect(url_for("index"))

    return app


def main():
    load_tasks()
    while True:
        print("\nTo-Do List Manager")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Remove Task")
        print("4. Edit Task")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            task = input("Enter the task: ")
            add_task(task)
        elif choice == '2':
            list_tasks()
        elif choice == '3':
            try:
                task_number = int(input("Enter the task number to remove: "))
            except ValueError:
                print("Invalid number.")
                continue
            remove_task(task_number)
        elif choice == '4':
            try:
                task_number = int(input("Enter the task number to edit: "))
            except ValueError:
                print("Invalid number.")
                continue
            new_task = input("Enter the new task: ")
            edit_task(task_number, new_task)
        elif choice == '5':
            print("Exiting To-Do List Manager.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--web", action="store_true", help="Start web interface")
    parser.add_argument("--host", default="127.0.0.1", help="Host for web server")
    parser.add_argument("--port", type=int, default=5000, help="Port for web server")
    args = parser.parse_args()
    if args.web:
        app = create_app()
        app.run(host=args.host, port=args.port)
    else:
        main()