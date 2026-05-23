from __future__ import annotations

import argparse
import sys

from tasks.core import add_task, complete_task, delete_task, list_tasks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tasks", description="Simple task manager")
    sub = parser.add_subparsers(dest="cmd", required=True)

    add_p = sub.add_parser("add", help="Add a new task")
    add_p.add_argument("title", help="Task title")

    sub.add_parser("list", help="List all tasks")

    done_p = sub.add_parser("done", help="Mark a task as complete")
    done_p.add_argument("id", type=int, help="Task ID")

    del_p = sub.add_parser("delete", help="Delete a task")
    del_p.add_argument("id", type=int, help="Task ID")

    args = parser.parse_args(argv)

    if args.cmd == "add":
        task = add_task(args.title)
        print(f"Added #{task['id']}: {task['title']}")

    elif args.cmd == "list":
        tasks = list_tasks()
        if not tasks:
            print("No tasks yet.")
        for t in tasks:
            status = "x" if t["done"] else " "
            print(f"[{status}] #{t['id']} {t['title']}")

    elif args.cmd == "done":
        task = complete_task(args.id)
        if task:
            print(f"Completed #{task['id']}: {task['title']}")
        else:
            print(f"Task #{args.id} not found.", file=sys.stderr)
            return 1

    elif args.cmd == "delete":
        if delete_task(args.id):
            print(f"Deleted #{args.id}")
        else:
            print(f"Task #{args.id} not found.", file=sys.stderr)
            return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
