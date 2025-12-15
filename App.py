from functions import get_todos, write_todos
#import function
import time


now = time.strftime("%b %d, %Y %I:%M%p")
print('it is', now)
while True:
    user_action = input("add, show, edit, complete, exit: ")
    user_action = user_action.strip()

    if user_action.startswith("add"):
        todo = user_action[4:]

        todos = get_todos()

        todos.append(todo + '\n')

        write_todos(todos,'todos.txt')

    elif user_action.startswith('show'):

        todos = get_todos()

        for index, item in enumerate(todos):
            item = item.strip('\n')
            row = f"{index + 1}.{item}"
            print(row)

    elif user_action.startswith('edit'):
        try:
            number = int(user_action[5:])
            number = number - 1

            todos = get_todos()

            new_todo = input('Enter new todo:')
            todos[number] = new_todo

            write_todos(todos, 'todos.txt')
        except ValueError:
            print('Invalid input')
            continue

    elif user_action.startswith('complete'):
        try:
            number = int(user_action[9:])

            todos = get_todos()

            index = number - 1
            todo_to_remove = todos[index].strip('\n')
            todos.pop(index)

            write_todos(todos, 'todos.txt')
        except IndexError:
            print('no item with that number')

    elif user_action.startswith('exit'):
        break

    else:
        print('Invalid input')

print('Goodbye')
