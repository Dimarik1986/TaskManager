from task_manager import TaskManager


def main():
    manager = TaskManager()
    manager.load_json_file()
    while True:
        print("1. Add task \n2. Show tasks \n3. Complete tasks \n4. Delete tasks  \n5. Exit ")
        result = int(input("Choice option: "))
        match result:
            case 1:
                t = input("Enter task: ")
                manager.add_task(t)
            case 2:
                manager.show_tasks()

            case 3:
                task = int(input("Enter complete task: "))
                manager.complete_task(task)
                print(f"Task completed: {task}")
            case 4:
                del_id = int(input("Enter witch task delete: "))
                manager.delete_task(del_id)
                print(f"4. Delete task {del_id}")

            case 5:
                print("5. Exit")
                manager.create_json_file()
                break
            case _:
                print("Invalid option")


if __name__ == "__main__":
    main()
