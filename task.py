class Task:
    def __init__(self, task, id_num, is_completed):
        self.task = task
        self.id_num = id_num
        self.is_completed = is_completed

    def init_dict(self):
        return {
            "task": self.task,
            "task_id": self.id_num,
            "task_is_completed": self.is_completed
        }
