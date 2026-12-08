import sqlite3

conn = sqlite3.connect("gremlin.db")
conn.row_factory = sqlite3.Row

while True:
    print("\n1. View tasks")
    print("2. Delete a task by id")
    print("3. Exit")

    choice = input("\nChoose: ").strip()

    if choice == "1":
        rows = conn.execute("SELECT * FROM tasks ORDER BY id").fetchall()
        print()
        for row in rows:
            print(dict(row))

    elif choice == "2":
        task_id = input("Task id to delete: ").strip()
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        print("Deleted, probably.")

    elif choice == "3":
        break

conn.close()