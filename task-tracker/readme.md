# Task Tracker

A simple command line task tracker written in Python. Tasks are saved in `tasks.json`.

## Run

```bash
python3 task_tracker.py
```

Then type one command.

## Commands

| Command | What it does |
|---|---|
| `add "Buy milk" "2 litres"` | add a task with a description |
| `update "Buy milk" "Buy bread"` | rename a task |
| `mark "Buy bread" done` | set status: `todo`, `in-progress` or `done` |
| `delete "Buy bread"` | delete a task |
| `list` | show all tasks |
| `list done` | show tasks with that status |