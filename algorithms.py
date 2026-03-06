def first_fit(blocks, processes):
    allocation = [-1] * len(processes)
    remaining = blocks.copy()

    for i in range(len(processes)):
        for j in range(len(remaining)):
            if remaining[j] >= processes[i]:
                allocation[i] = j
                remaining[j] -= processes[i]
                break

    return allocation, remaining


def best_fit(blocks, processes):
    allocation = [-1] * len(processes)
    remaining = blocks.copy()

    for i in range(len(processes)):
        best_index = -1

        for j in range(len(remaining)):
            if remaining[j] >= processes[i]:
                if best_index == -1 or remaining[j] < remaining[best_index]:
                    best_index = j

        if best_index != -1:
            allocation[i] = best_index
            remaining[best_index] -= processes[i]

    return allocation, remaining


def worst_fit(blocks, processes):
    allocation = [-1] * len(processes)
    remaining = blocks.copy()

    for i in range(len(processes)):
        worst_index = -1

        for j in range(len(remaining)):
            if remaining[j] >= processes[i]:
                if worst_index == -1 or remaining[j] > remaining[worst_index]:
                    worst_index = j

        if worst_index != -1:
            allocation[i] = worst_index
            remaining[worst_index] -= processes[i]

    return allocation, remaining


def next_fit(blocks, processes):
    allocation = [-1] * len(processes)
    remaining = blocks.copy()

    pointer = 0

    for i in range(len(processes)):
        count = 0

        while count < len(remaining):
            if remaining[pointer] >= processes[i]:
                allocation[i] = pointer
                remaining[pointer] -= processes[i]
                break

            pointer = (pointer + 1) % len(remaining)
            count += 1

    return allocation, remaining