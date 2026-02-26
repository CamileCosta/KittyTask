import json
import os
from datetime import datetime

TASKS = "tasks_kitty.json"

EMOJIS = {
    'cat': '🐱',
    'paw': '🐾',
    'fish': '🐟',
    'ball': '🧶',
    'bed': '🛏️',
    'done': '✅',
    'pending': '⬜',
    'food': '🍲',
    'water': '💧',
    'toy': '🎾'
}

class KittyTask:
    def __init__(self, description, category="toy", done=False, creation_date=None, conclusion_date=None):
        self.description = description
        self.category = category
        self.done = False
        self.creation_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.conclusion_date = None

    def to_dict(self):
        return {
            'description': self.description,
            'category': self.category,
            'done': self.done,
            'creation_date': self.creation_date,
            'conclusion_date': self.conclusion_date
        }

    @classmethod
    def from_dict(cls, data):
        task = cls(
            description=data['description'],
            category=data['category', 'toy'],
            done=data['done', False],
            creation_date=data.get['creation_date'],
            conclusion_date=data.get['conclusion_date']
        )
        return task

    def __str__(self):
        status = EMOJIS['done'] if self.done else EMOJIS['pending']
        kitty = EMOJIS['cat'] if self.category == "toy" else ""
        return f"{status} {self.description} {self.get_emoji_category()}"

    def get_emoji_category(self):
        pass


def show_menu():
    print(f"""
{EMOJIS['cat']} ===== KITTY TASKS MENU ===== {EMOJIS['cat']}
1 . {EMOJIS['ball']} Add new task
2 . {EMOJIS['toy']} List all tasks
3 . {EMOJIS['pending']} Show pending tasks
4 . {EMOJIS['done']} Show done tasks
5 . {EMOJIS['fish']} Mark task as done
6 . {EMOJIS['bed']} Remove task
7 . {EMOJIS['paw']} Choose an option: """)


class KittyTaskManager:
    def __init__(self):
        self.task = []
        self.tasks = []
        self.load_task()

    def add_task(self, description, category='toy'):
        if not description:
            print(f"{EMOJIS['cat']} Meow? You didn't say what to do!")
            return False

        new_task = KittyTask(description, category)
        self.task.append(new_task)
        self.save_task()
        print(f"{EMOJIS['paw']} Task added: {description}")
        return True

    def list_tasks(self, filter_by=None):
        if not self.task:
            print(f"{EMOJIS['bed']} No tasks found! The kitty is sleeping...")
            return
        print(f"\n{EMOJIS['cat']} ===== MY TASKS ===== {EMOJIS['cat']}")
        print('Time to play! Here are your tasks:\n')

        for i, task in enumerate(self.task, 1):
            if filter == 'pending' and task.done:
                continue
            if filter == 'done' and task.done:
                continue

            print(f"{i}. {task}")

    def mark_done(self, index):
        try:
            index = int(index)
            if 1 <= index <= len(self.tasks):

                task = self.tasks[index - 1]

                if not task.done:
                    task.done = True
                    task.conclusion_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    self.save_tasks()
                    print(f"{EMOJIS['done']} Task completed: {self.task.description}")
                else:
                    print(f"{EMOJIS['cat']} This task was already done!")
            else:
                print(f"{EMOJIS['cat']} Number of task invalid!")
        except ValueError:
            print(f"{EMOJIS['cat']} Please, enter a valid number!")

    def remove_task(self, index):
        try:
            index = int(index)
            if 1 <= index <= len(self.task):
                task_removed = self.task.pop(index - 1)
                self.save_task()
                print(f"{EMOJIS['paw']} Task removed: {task_removed.description}")
            else:
                print(f"{EMOJIS['cat']} Number of task invalid!")
        except ValueError:
            print(f"{EMOJIS ['cat']} Please, enter a valid number!")

    def save_task(self):
        data = [task.to_dict() for task in self.task]

        try:
            with open(TASKS, 'w') as file:
                json.dump(data, file)
        except Exception as e:
            print(f"{EMOJIS['cat']} Error to save tasks: {e}")

    def load_task(self):
        if not os.path.exists(TASKS):
            print(f"{EMOJIS['cat']} Tasks file not found! Starting from scratch...")
            return

        try:
            with open(TASKS, 'r') as file:
                data = json.load(file)

                self.task = [KittyTask.from_dict(item) for item in data]
                print(f"{EMOJIS['paw']} Tasks loaded! You have {len(self.task)} tasks.")
        except Exception as e:
            print(f"{EMOJIS['cat']} Error to load tasks: {e}")

    def save_tasks(self):
        pass


def main():
    print(f"""
    {EMOJIS['cat']} Welcome to KIttyTasks! {EMOJIS['cat']}
    Your cat-faced task manager.

    Let's organize your life like a feline!""")

    manager = KittyTaskManager()
    if manager.task:
        print(f"\n{EMOJIS['paw']} Found {len(manager.task)} save tasks! 🐱")
    else:
        print(f"\n{EMOJIS['bed']} Tasks not found! Let's add some tasks!")

    while True:
        show_menu()
        option = input()

        if option == '1':
            description = input(f"{EMOJIS ['ball']} What's your description?")
            print(f"\n Available categories:")
            print("1 . Toy 🎾 (default)")
            print("2. Food 🍲")
            print("3. Water 💧")
            print("4. Bed 🛏️")

            cat_option = input("Choose a category:")

            categories = {
                '1': 'toy',
                '2': 'food',
                '3': 'water',
                '4': 'bed'
            }

            category = categories.get(cat_option, 'toy')
            manager.add_task(description, category)

        elif option == '2':
           manager.list_tasks()
        elif option == '3':
            manager.list_tasks(filter_by='pending')
        elif option == '4':
            manager.list_tasks(filter_by='done')

        elif option == '5':

            if not manager.task:
                print(f"{EMOJIS['cat']} No tasks found to mark!")
                continue

            manager.list_tasks(filter_by='pending')
            num = input(f"{EMOJIS['fish']} Number of tasks done: ")
            manager.mark_done(num)

        elif option == '6':
            if not manager.task:
                print(f"{EMOJIS['cat']} No tasks found to remove!")
                continue

            manager.list_tasks()
            num = input (f"{EMOJIS['fish']} Number of tasks to remove: ")
            manager.remove_task(num)

        elif option == '7':
            print(f"\n{EMOJIS['bed']} See you soon! The kitty is going to sleep...")
            break

        else:
            print(f"{EMOJIS['cat']} Meow? Invalid option! Try 1 to 7.")

        input(f"\n{EMOJIS['paw']} Press ENTER to continue...")

if __name__ == '__main__':
    main()



