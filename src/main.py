""" 
input:
k m
r1 r2 r3 ... rm

simulate_fifo(k, requests)
simulate_lru(k, requests)
simulate_optff(k, requests)
"""

import sys
from policies import simulate_fifo, simulate_lru, simulate_optff


def read_input_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        tokens = f.read().split()

    if len(tokens) < 2:
        raise ValueError("Input file must contain at least k and m.")

    k = int(tokens[0])
    m = int(tokens[1])
    requests = list(map(int, tokens[2:]))

    if len(requests) != m:
        raise ValueError(f"Expected {m} requests, but found {len(requests)}.")

    return k, m, requests


def main():
    if len(sys.argv) != 2:
        print("Usage: python src/main.py <input_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    k, m, requests = read_input_file(input_file)

    fifo_misses = simulate_fifo(k, requests)
    lru_misses = simulate_lru(k, requests)
    optff_misses = simulate_optff(k, requests)

    print(f"FIFO : {fifo_misses}")
    print(f"LRU : {lru_misses}")
    print(f"OPTFF : {optff_misses}")


if __name__ == "__main__":
    main()
