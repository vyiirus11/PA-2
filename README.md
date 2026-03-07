
# Programming Assignment 2

## Student Info

- **Name:** Helen Dang  
- **UFID:**  58380926

---

## How to Run

Make sure you are using **Python 3.6 or higher**.

From the base directory (`./PA-2/`), run:

```bash
python src/main.py <input_file>
```

For example:

```bash
python src/main.py data/example.in
```

Expected printed output in the terminal:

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

Results for the three nontrivial input files:

| Input File | k   | m   | FIFO | LRU | OPTFF |
|-----------|-----|-----|------|-----|-------|
| input1.in | 3    |   60  |  45    |  50   |    31   |
| input2.in |  3   |   64  |  56    |   48  |     33  |
| input3.in |   4  |   64  |  40    |   19  |     19  |

</br>

OPTFF has the fewest misses in all three input files because it knows the full request sequence and always evicts the item whose next request occurs farthest in the future.

FIFO and LRU perform differently depending on the request pattern. In input1, FIFO performs slightly better than LRU, while in input2 LRU performs better than FIFO. This happens because LRU takes advantage of temporal locality by keeping recently used items in the cache, while FIFO only evicts items based on insertion order.


### Question 2: Bad Sequence for FIFO and LRU

I chose FIFO for k=3. Yes, there exists a request sequence where OPTFF has strictly fewer misses than FIFO.

**Sequence:** 1 2 3 1 4 2 3 1 4

**FIFO misses: 6**  
(Cache changes: miss1→; miss2→; miss3→; hit1; miss4 evict1→; hit2; hit3; miss1 evict2→; hit4.)

**OPTFF misses: 4**  
(OPT evicts item with farthest next use, evict3 first since next3 late; keeps hits better.)

FIFO is a very simple caching strategy that follows the "first in, first out" policy. It does not care about the future and does not know what's coming next in the access sequence. In this problem, it kicks out item 1 just when it is needed again shortly after, and this causes extra misses later on when item 1 is requested again. OPTFF is a much, much better strategy since it is an optimal strategy and gets to know the entire access sequence in advance. It will always evict the item whose next access is farthest in the future, and this strategy works perfectly in this problem since the access sequence has repeating patterns.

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