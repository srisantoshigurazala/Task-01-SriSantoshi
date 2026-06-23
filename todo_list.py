# ============================================================
#  PROJECT 1 — TO-DO LIST
#  DecodeLabs Industrial Training | Batch 2026
#  Author : [G.Sri Santoshi]
# ============================================================

import json
import os

# ----------------------------------------------------------
# STORAGE LAYER  (The "Database Table" in RAM)
# A list of dictionaries — exactly like the In-Memory DB
# diagram showed: each dict = one row, list = full table
# ----------------------------------------------------------
my_tasks = []        # The Zero of Lists  →  my_tasks = []
task_counter = 0     # Acts as our Primary Key (auto-increment ID)

SAVE_FILE = "tasks.json"   # Persistence: RAM → Disk (avoids Volatile Trap)


# ----------------------------------------------------------
# PERSISTENCE FUNCTIONS  (Fixes the Volatile Trap)
# ----------------------------------------------------------

def load_tasks():
    """Load tasks from disk into RAM on startup."""
    global my_tasks, task_counter
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)
            my_tasks = data.get("tasks", [])
            task_counter = data.get("counter", 0)


def save_tasks():
    """Serialise RAM → JSON file (exactly like the Engineering Requires
    Persistence diagram: Variables → Serialization(JSON) → Disk)."""
    with open(SAVE_FILE, "w") as f:
        json.dump({"tasks": my_tasks, "counter": task_counter}, f, indent=2)


# ----------------------------------------------------------
# DATA LOGIC LAYER  (The MODEL — keep it separate from UI)
# ----------------------------------------------------------

def add_task(description):
    """
    INSERT operation.
    dict  →  Table Row   (as shown in the In-Memory Database diagram)
    list.append(row)  →  INSERT INTO
    """
    global task_counter
    task_counter += 1
    new_task = {
        "id"         : task_counter,          # Primary Key
        "task"       : description,           # Data column
        "completed"  : False                  # Status column
    }
    my_tasks.append(new_task)                 # O(1) amortised — Dynamic Array
    save_tasks()
    print(f"\n  ✅  Task #{task_counter} added: '{description}'")


def view_tasks():
    """
    READ / SELECT operation.
    Uses enumerate() — the professional way (as shown in the
    Professional Polish diagram) — gives Index + Value together.
    """
    print("\n" + "=" * 45)
    print("  📋  YOUR TO-DO LIST")
    print("=" * 45)

    if not my_tasks:
        print("  (No tasks yet. Add one!)")
    else:
        # enumerate() instead of range(len()) — Pythonic ✔
        for index, row in enumerate(my_tasks, start=1):
            status = "✔" if row["completed"] else "○"
            print(f"  [{status}] {index}. (ID:{row['id']}) {row['task']}")

    print("=" * 45)


def mark_complete(task_number):
    """UPDATE operation — mark a task done by display number."""
    if 1 <= task_number <= len(my_tasks):
        my_tasks[task_number - 1]["completed"] = True
        save_tasks()
        print(f"\n  🎯  Task {task_number} marked as complete!")
    else:
        print("\n  ⚠️  Invalid task number.")


def delete_task(task_number):
    """DELETE operation — remove a task by display number."""
    if 1 <= task_number <= len(my_tasks):
        removed = my_tasks.pop(task_number - 1)
        save_tasks()
        print(f"\n  🗑️  Deleted: '{removed['task']}'")
    else:
        print("\n  ⚠️  Invalid task number.")


# ----------------------------------------------------------
# VIEW / UI LAYER  (Decoupled from data logic — MVC pattern)
# ----------------------------------------------------------

def show_menu():
    print("\n" + "-" * 45)
    print("  🛠️  TO-DO LIST MENU")
    print("-" * 45)
    print("  1. Add Task")
    print("  2. View All Tasks")
    print("  3. Mark Task as Complete")
    print("  4. Delete Task")
    print("  5. Exit")
    print("-" * 45)


def main():
    """
    Entry point — the Gatekeeper pattern from the last diagram:
        if __name__ == '__main__':
            main()
    Separates runnable script from importable module.
    """
    load_tasks()   # Restore persisted data from disk on startup
    print("\n  🚀  Welcome to DecodeLabs To-Do App!")

    while True:
        show_menu()
        choice = input("  Enter choice (1-5): ").strip()

        if choice == "1":
            desc = input("  Enter task description: ").strip()
            if desc:
                add_task(desc)
            else:
                print("  ⚠️  Task cannot be empty.")

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            view_tasks()
            try:
                num = int(input("  Enter task number to mark complete: "))
                mark_complete(num)
            except ValueError:
                print("  ⚠️  Please enter a valid number.")

        elif choice == "4":
            view_tasks()
            try:
                num = int(input("  Enter task number to delete: "))
                delete_task(num)
            except ValueError:
                print("  ⚠️  Please enter a valid number.")

        elif choice == "5":
            print("\n  👋  Goodbye! Keep coding.\n")
            break

        else:
            print("  ⚠️  Invalid choice. Enter 1 to 5.")


# ----------------------------------------------------------
# GATEKEEPER  (as shown in Project 1 Is The Gatekeeper slide)
# ----------------------------------------------------------
if __name__ == "__main__":
    main()
