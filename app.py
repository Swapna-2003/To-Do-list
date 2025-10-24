from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory list to store tasks
tasks = []

@app.route('/', methods=['GET', 'POST'])
def todo_list():
    message = None

    if request.method == 'POST':
        task = request.form.get('task')
        if task:
            tasks.append(task)
            message = f"Task '{task}' added successfully!"
        else:
            message = "Please enter a valid task."

    return render_template('todo.html', tasks=tasks, message=message)

@app.route('/delete/<int:task_index>')
def delete_task(task_index):
    if 0 <= task_index < len(tasks):
        removed = tasks.pop(task_index)
        message = f"Task '{removed}' deleted successfully!"
    else:
        message = "Invalid task index."
    return render_template('todo.html', tasks=tasks, message=message)

if __name__ == '__main__':
    app.run(debug=True)
