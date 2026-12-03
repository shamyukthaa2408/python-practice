tasks = []
print("Enter your tasks. Type done to finish.")
while True:
    task = input("Task: ")
    if task == "done":
        break
    tasks.append(task)
print("\nYour tasks:")
for i in range(len(tasks)):
    print(i + 1, tasks[i])
choice = int(input("Enter the task number to remove: "))
if choice < 1 or choice > len(tasks):
    print("Invalid number. No task removed.")
else:
    removed = tasks.pop(choice - 1)
    print("Removed:", removed)
print("\nUpdated tasks:")
for i in range(len(tasks)):
    print(i + 1, tasks[i])
