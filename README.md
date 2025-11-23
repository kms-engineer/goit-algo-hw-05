# Algorithms Homework 05 - Substring Search Comparison

## Task

Compare substring search algorithms: **Boyer-Moore**, **Knuth-Morris-Pratt (KMP)**, and **Rabin-Karp**.

---

## Results

### Article 1

| Algorithm | Existing (sec) | Fictional (sec) |
|-----------|----------------|-----------------|
| **Boyer-Moore** | **0.006** | **0.054** |
| KMP | 0.050 | 0.952 |
| Rabin-Karp | 0.058 | 1.456 |

### Article 2

| Algorithm | Existing (sec) | Fictional (sec) |
|-----------|----------------|-----------------|
| **Boyer-Moore** | **0.001** | **0.076** |
| KMP | 0.003 | 1.334 |
| Rabin-Karp | 0.003 | 2.112 |

---

## Conclusions

1. **Boyer-Moore is the fastest** algorithm in all tests (both articles, both pattern types)

2. **Performance ranking**:
   - Boyer-Moore: ~10-20x faster than others
   - KMP: second place
   - Rabin-Karp: slowest

3. **Why Boyer-Moore wins**:
   - Uses skip table to jump over characters
   - Compares pattern from right to left (faster mismatch detection)
   - For fictional patterns: ~20x faster than KMP/Rabin-Karp

4. **Fictional vs Existing patterns**: All algorithms are slower on fictional patterns (full text scan required)

---

## Usage

```bash
python task3.py
```
