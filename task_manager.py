import json

from task import Task


class TaskManager:

    def __init__(self):
        self.tasks = []
        self.last_id = 0

    def add_task(self, task):
        self.last_id += 1
        new_task = Task(task, self.last_id, False)
        self.tasks.append(new_task)
        print(f"Task '{task}' added successfully id = {self.last_id}")
        self.create_json_file()

    def show_tasks(self):
        print("\nList of tasks:")

        if not self.tasks:
            print("No tasks added")
            return

        for item in self.tasks:
            status = "completed" if item.is_completed else "not completed"
            print(f"{item.id_num} | {item.task} | {status}")

    def complete_task(self, task_id):
        result = find_task_by_id(self,task_id)
        if result:
            result.is_completed = True
            print(f"Task {task_id} completed")
            self.create_json_file()
        else:
            print("Task not found")

    def delete_task(self, task_id):
        result = find_task_by_id(self,task_id)
        if result:
            self.tasks.remove(result)
            print(f"Task {task_id} deleted")
            self.create_json_file()
        else:
            print("Task not found")

    def create_json_file(self, file_name="tasks.json"):
        data = {
            "last_id": self.last_id,
            "tasks": [task.init_dict() for task in self.tasks]
        }

        with open(file_name, "w") as file:
            json.dump(data, file, indent=4)

    def load_json_file(self, file_name="tasks.json"):
        try:
            with open(file_name, "r") as file:
                data = json.load(file)

                self.last_id = data.get("last_id", 0)
                self.tasks = []

                for item in data.get("tasks", []):
                    task = Task(
                        item["task"],
                        item["task_id"],
                        item["task_is_completed"]
                    )
                    self.tasks.append(task)

        except FileNotFoundError:
            self.tasks = []
            self.last_id = 0

    def find_task_by_id(self, task_id):
        for item in self.tasks:
            if item.id_num == task_id:
                return item
        return None
