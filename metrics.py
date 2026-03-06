def calculate_metrics(blocks, remaining):

    total = sum(blocks)
    free = sum(remaining)
    used = total - free
    fragmentation = free

    return total, used, free, fragmentation