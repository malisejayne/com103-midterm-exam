# COM 103 Final Project - Task Tracker


# 1. Input project details
project_title = input("Enter the project title: ")
group_name = input("Enter the group name: ")

# 2. Hardcoded task types (name + hours)
task_names = [
    "Program Logic / Coding",
    "UI / Output Formatting",
    "Testing & Debugging",
    "Documentation / README",
    "Presentation Slides"
]

task_hours = [6, 3, 2, 2, 2]

# Display task types using a loop
print("\n==========================================")
print("   COM 103 PROJECT -- TASK TYPES")
print("==========================================")

# Loop to display the task list
for i in range(5):  # There are 5 tasks
    print(f"{i+1}. {task_names[i]} [{task_hours[i]} hours]")

print("==========================================")

# 3. Accept 4 task assignments
assigned_tasks = []
total_points = 0
tasks_assigned = 0

for i in range(4):  # We will take 4 assignments
    print(f"\n--- TASK {i+1} ---")
    
    task_num = int(input("Enter task number (1-5), or 0 to skip: "))

    # If the task number is 0, we skip the assignment
    if task_num == 0:
        continue

    if 1 <= task_num <= 5:  # If the task number is valid
        member_name = input("Enter member's name: ")
        status = input("Enter status (done/pending): ").lower()

        # Assign points based on status
        if status == "done":
            points = 2
        elif status == "pending":
            points = 1
        else:
            print("Invalid status. Please use 'done' or 'pending'.")
            continue
        
        # Add points and task to the list
        total_points += points
        tasks_assigned += 1
        
        assigned_tasks.append({
            "task_name": task_names[task_num - 1],
            "task_hours": task_hours[task_num - 1],
            "member_name": member_name,
            "status": status,
            "points": points
        })

# 4. Calculate the total points and progress
if tasks_assigned > 0:
    max_points = tasks_assigned * 2  # 2 points per assigned task
    progress = (total_points / max_points) * 100
else:
    max_points = 0
    progress = 0

# 5. Determine project status
if progress >= 75:
    project_status = "PROJECT READY!"
elif progress >= 50:
    project_status = "ON TRACK."
else:
    project_status = "NEEDS MORE WORK!"

# 6. Print the project board
print("\n================================================")
print(f"     {project_title} -- TASK BOARD")
print("================================================")
print(f"Project : {project_title}")
print(f"Group   : {group_name}")
print("------------------------------------------------")

# Print details for each assigned task
for i in range(len(assigned_tasks)):
    task = assigned_tasks[i]
    print(f"Task {i+1}: {task['task_name']:<25} [{task['task_hours']} hours]")
    print(f"    Assigned to : {task['member_name']}")
    print(f"    Status      : {task['status']}")
    print(f"    Points      : {task['points']} / 2\n")

print("------------------------------------------------")
print(f"Total Points Earned   : {total_points} / {max_points}")
print(f"Progress              : {int(progress)}%")
print(f"Project Status        : {project_status}")
print("================================================")