from collections import deque

""" 
vars: miss, order, cache, item
simulate_fifo(k, requests)
simulate_lru(k, requests)
simulate_optff(k, requests)
"""

def simulate_fifo(k, requests):
    cache = set()
    order = deque()
    miss = 0

    for item in requests:
        if item in cache:
            continue

        miss += 1

        if len(cache) == k:
            evicted = order.popleft()
            cache.remove(evicted)

        cache.add(item)
        order.append(item)

    return miss

def simulate_lru(k, requests):
    cache = set()
    last_used = {}
    miss = 0

    for i, item in enumerate(requests):
        if item in cache:
            last_used[item] = i
            continue

        miss += 1

        if len(cache) == k:
            evicted = min(cache, key=lambda x: last_used[x])
            cache.remove(evicted)
            del last_used[evicted]

        cache.add(item)
        last_used[item] = i

    return miss


def next_use_index(requests, start_index, target):
    for j in range(start_index + 1, len(requests)):
        if requests[j] == target:
            return j
    return float("inf")


def simulate_optff(k, requests):
    cache = set()
    miss = 0

    for i, item in enumerate(requests):
        if item in cache:
            continue

        miss += 1

        if len(cache) < k:
            cache.add(item)
            continue

        evicted = max(cache, key=lambda x: next_use_index(requests, i, x))
        cache.remove(evicted)
        cache.add(item)

    return miss
