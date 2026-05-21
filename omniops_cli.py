#!/usr/bin/env python3
import argparse
from omniops import db, core

def main():
    parser = argparse.ArgumentParser(description="OmniOps AI Framework CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # init command
    init_parser = subparsers.add_parser("init", help="Initialize the database")

    # project commands
    add_project_parser = subparsers.add_parser("add-project", help="Add a new project")
    add_project_parser.add_argument("name", help="Name of the project")
    add_project_parser.add_argument("--desc", default="", help="Description of the project")

    list_projects_parser = subparsers.add_parser("projects", help="List all projects")

    # task commands
    add_task_parser = subparsers.add_parser("add-task", help="Add a manual task")
    add_task_parser.add_argument("project_id", type=int, help="ID of the project")
    add_task_parser.add_argument("title", help="Title of the task")
    add_task_parser.add_argument("--deadline", help="Deadline (e.g. YYYY-MM-DD)")

    list_tasks_parser = subparsers.add_parser("tasks", help="List tasks")
    list_tasks_parser.add_argument("--project_id", type=int, help="Filter by project ID")

    # meeting analysis command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze meeting notes to extract tasks")
    analyze_parser.add_argument("project_id", type=int, help="ID of the project the meeting belongs to")
    analyze_parser.add_argument("file", help="Path to the text file containing meeting notes")

    # daily briefing
    briefing_parser = subparsers.add_parser("briefing", help="Generate daily briefing")

    args = parser.parse_args()

    if args.command == "init":
        db.init_db()
        print("Database initialized.")

    elif args.command == "add-project":
        pid = db.add_project(args.name, args.desc)
        if pid:
            print(f"Project '{args.name}' added with ID {pid}")
        else:
            print(f"Project '{args.name}' already exists.")

    elif args.command == "projects":
        projects = db.list_projects()
        for p in projects:
            print(f"ID: {p['id']} | Name: {p['name']} | Desc: {p['description']}")

    elif args.command == "add-task":
        tid = db.add_task(args.project_id, args.title, deadline=args.deadline)
        print(f"Task added with ID {tid}")

    elif args.command == "tasks":
        tasks = db.list_tasks(args.project_id)
        for t in tasks:
            proj = t.get('project_name') or 'N/A'
            deadline = f"(Due: {t.get('deadline')})" if t.get('deadline') else ""
            print(f"[{proj}] ID: {t['id']} | {t['title']} | Status: {t['status']} {deadline}")

    elif args.command == "analyze":
        try:
            with open(args.file, 'r') as f:
                notes = f.read()

            print("Analyzing meeting notes...")
            result = core.analyze_meeting_notes(notes)

            print(f"Summary: {result['summary']}")
            for task in result['tasks']:
                tid = db.add_task(args.project_id, task['title'], deadline=task['deadline'])
                print(f"Extracted and added task: '{task['title']}' (ID: {tid})")

        except FileNotFoundError:
            print(f"File not found: {args.file}")

    elif args.command == "briefing":
        tasks = db.list_tasks()
        briefing = core.generate_daily_briefing(tasks)
        print(briefing)

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
