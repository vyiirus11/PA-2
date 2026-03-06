
# Programming Assignment 2

## Student Info

- **Name:** Helen Dang  
- **UFID:**  58380926

---

## How to Run

Make sure you are using **Python 3.6 or higher**.

From the base directory (`./Programming-Assignment-2/`), run:

```bash
python src/main.py <input_file>
```

Keep in mind the location of the input file. For example:

```bash
python src/main.py data/example.in
```

Expected output printed to the terminal:

```text
FIFO : 45
LRU  : 50
OPTFF: 31
```

This output should match:

```text
data/example.out
```

---

## Input Format

```text
k m
r1 r2 r3 ... rm
```

Where:

- `k` = cache capacity (`k ≥ 1`)
- `m` = number of requests
- `r1 ... rm` = sequence of integer item IDs

All values may be separated by spaces or newlines.

---

## Output Format

```text
FIFO  : <number_of_misses>
LRU   : <number_of_misses>
OPTFF : <number_of_misses>
```

---

## Assumptions

- Input files follow the required format.  
- `k ≥ 1`.  
- `m ≥ 1`.  
- Request IDs are integers.  
- Tokens may be separated by spaces or newlines.  

---

## Written Component

### Question 1: Empirical Comparison

Results across three nontrivial input files (each with 50 or more requests):

| Input File | k   | m   | FIFO | LRU | OPTFF |
|-----------|-----|-----|------|-----|-------|
| input1.in | 3    |   60  |  45    |  50   |    31   |
| input2.in |  3   |   64  |  56    |   48  |     33  |
| input3.in |   4  |   64  |  40    |   19  |     19  |

Yes, OPTFF has the least number of misses in all cases because it is looking ahead to evict the item that is to be used the farthest in the future. In general, the number of misses for the FIFO algorithm is more than that of the LRU algorithm, since the latter uses the recency of use to its advantage. 


### Question 2: Bad Sequence for FIFO and LRU
I have chosen k = 3 for the FIFO algorithm. There is a sequence for which OPTFF has fewer misses than FIFO, and the misses are strict.

Sequence: 1, 2, 3, 1, 4, 2, 3, 1, 4

FIFO misses: 1, 2, 3, 4 (evicts 1), 2 (evicts 3), 3 (evicts 4), 1 (evicts 2) => 7 misses

OPTFF misses: 1, 2, 3, 4 (evicts 3, since 3 is at pos 7 next), 2 (evicts nothing, since 2 is recent),

### Question 3: Proof That OPTFF Is Optimal

OPTFF is Belady’s Farthest-in-Future algorithm. Let A be any offline algorithm that knows the full request sequence. We prove OPTFF has no more misses than A on any fixed sequence.
​

We use induction on the number of steps j. The key invariant: there exists an optimal reduced schedule S that matches OPTFF (S_FF) up to step j.

Base: j=0, true (empty caches).

Assume true up to j. At step j+1, request d.

If d in cache, both do nothing.

If both evict same item, match.

If S_FF evicts e but S evicts f (f needed before e), swap in S to keep f longer like S_FF. This doesn't increase misses and keeps reduced property.
​

Transforming shows S_FF never does worse. Thus, OPTFF ≤ A misses.