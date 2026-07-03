todo_list = ["1. Buy groceries", "2. Call mom", "3. Finish project"]
print("Todo List:")
for task in todo_list:
    print(task)
    entered_task = input("Enter a new task: ")
    todo_list.append(entered_task)
    print("Updated Todo List:")
    for task in todo_list:
        print(task)
        
