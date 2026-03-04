# Task Scheduler using Topological Sort

tasks        = ['A', 'B', 'C']
dependencies = [('B', 'A'), ('C', 'B')]

# ('B', 'A') means -> B must run before A
# ('C', 'B') means -> C must run before B


def schedule_tasks(tasks, dependencies):

    # Step 1: Count how many tasks each task is waiting for
    in_degree = {}
    for task in tasks:
        in_degree[task] = 0

    for before, after in dependencies:
        in_degree[after] += 1

    # in_degree = { 'A': 1, 'B': 1, 'C': 0 }
    # C is free to run, A and B are waiting

    # Step 2: Add free tasks to the queue
    queue = []
    for task in tasks:
        if in_degree[task] == 0:
            queue.append(task)

    # queue = ['C']

    # Step 3: Run tasks and unlock the next ones
    result = []

    while queue:
        current = queue.pop(0)
        result.append(current)

        for before, after in dependencies:
            if before == current:
                in_degree[after] -= 1
                if in_degree[after] == 0:
                    queue.append(after)

    return result


output = schedule_tasks(tasks, dependencies)
print("Input tasks      :", tasks)
print("Dependencies     :", dependencies)
print("Execution Order  :", output)

# Output: ['C', 'B', 'A']