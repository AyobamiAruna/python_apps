import FreeSimpleGUI
import functions
import time
import os

if not os.path.exists('todos.txt'):
    with open('todos.txt', 'w') as file:
        pass

FreeSimpleGUI.theme('DarkTeal12')

clock = FreeSimpleGUI.Text('', key='clock')
label = FreeSimpleGUI.Text("type in a to_do")
input_box = FreeSimpleGUI.InputText(tooltip="enter todo", key="todo")
add_button = FreeSimpleGUI.Button("add")
List_box = FreeSimpleGUI.Listbox(values=functions.get_todos(),key='todos',
                                 enable_events=True, size=[45, 10])
edit_button = FreeSimpleGUI.Button("edit")
complete_button = FreeSimpleGUI.Button("complete")
exit_button = FreeSimpleGUI.Button("exit")

window = FreeSimpleGUI.Window('My To-Do-App',
                              layout=[[clock], [label], [input_box, add_button],
                                      [List_box, edit_button, complete_button], [exit_button]],
                              font=('Helvetica', 20))

while True:
    event, values = window.read(timeout=200)
    window["clock"].update(value=time.strftime("%b %d, %Y %H:%M %S"))
    match event:
        case "add":
            todos = functions.get_todos()
            new_todo = values['todo'] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window['todos'].update(values=todos)
        case "edit":
            try:
                todo_to_edit = values['todos'][0]
                new_todo = values['todo']

                todos = functions.get_todos()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo
                functions.write_todos(todos)
                window['todos'].update(values=todos)
            except IndexError:
                FreeSimpleGUI.popup("please select an item first.", font=('Helvetica', 20))

        case "complete":
            try:
                todo_to_complete = values['todos'][0]
                todos = functions.get_todos()
                todos.remove(todo_to_complete)
                functions.write_todos(todos)
                window['todos'].update(values=todos)
                window['todo'].update(value="")
            except IndexError:
                FreeSimpleGUI.popup("please select an item first.", font=('Helvetica', 20))

        case "exit":
            break
        case "todos":
            window['todo'].update(value=values['todos'][0])

        case FreeSimpleGUI.WIN_CLOSED:
            break

window.close()