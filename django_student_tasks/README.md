# Student Task Manager (Django)

A simple Advanced Web Programming project built with Django. It lets a user add, view, edit, complete, and delete study tasks.

## Requirements
- Python 3.10+
- pip

## Run on Windows
1. Extract the ZIP file.
2. Open the project folder in VS Code.
3. Open Terminal in VS Code and run:

```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

4. Open http://127.0.0.1:8000/ in your browser.

## Main features
- Add a task with title, description, and due date
- View all tasks
- Edit a task
- Mark a task as completed / not completed
- Delete a task

## GitHub
Create a new empty repository on GitHub, then run these commands in the project folder:

```bash
git init
git add .
git commit -m "Initial Django student task manager"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the URL with your own repository URL.

Do not upload the `venv` folder or your local database (`db.sqlite3`).
