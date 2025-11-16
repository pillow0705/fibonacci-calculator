# Fibonacci Calculator

High-performance Fibonacci sequence calculator with multiple algorithm implementations and performance comparison.

## Features

- **Multiple Algorithms**:
  - Recursive (naive, O(2^n))
  - Memoized recursive (O(n))
  - Iterative (O(n), space O(1))
  - Matrix exponentiation (O(log n))

- **Interactive CLI**: User-friendly command-line interface
- **Performance Benchmarking**: Compare algorithm speeds
- **Sequence Generation**: Generate entire Fibonacci sequences

## Quick Start

```bash
python fibonacci.py
```

## Usage

### Interactive Mode

```python
python fibonacci.py
```

The interactive CLI provides:
1. Calculate single Fibonacci number
2. Display sequence up to n
3. Benchmark different algorithms
4. Exit

### As a Module

```python
from fibonacci import FibonacciCalculator

# Calculate F(100)
result = FibonacciCalculator.iterative(100)
print(result)

# Generate sequence
sequence = FibonacciCalculator.sequence(10)
print(sequence)  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]

# Use generator
for fib in FibonacciCalculator.generator(20):
    print(fib)
```

## Algorithm Comparison

| Algorithm | Time Complexity | Space Complexity | Best For |
|-----------|----------------|------------------|----------|
| Recursive | O(2^n) | O(n) | Learning purposes |
| Memoized | O(n) | O(n) | Small to medium n |
| Iterative | O(n) | O(1) | General use |
| Matrix | O(log n) | O(log n) | Very large n |

## Performance Benchmark

Example output for F(30):

```
Recursive    ->              832040 (0.227350s)
Iterative    ->              832040 (0.000008s)
Memoized     ->              832040 (0.000012s)
Matrix       ->              832040 (0.000045s)
```

## Mathematical Background

The Fibonacci sequence is defined as:
- F(0) = 0
- F(1) = 1
- F(n) = F(n-1) + F(n-2) for n ≥ 2

Sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89...

## Requirements

- Python 3.6+
- No external dependencies

## Examples

### Calculate Large Fibonacci Numbers

```python
from fibonacci import FibonacciCalculator

# F(1000) using iterative method
print(FibonacciCalculator.iterative(1000))
```

### Generate First 20 Terms

```python
from fibonacci import FibonacciCalculator

sequence = FibonacciCalculator.sequence(20)
for i, fib in enumerate(sequence):
    print(f"F({i}) = {fib}")
```

### Benchmark Performance

```python
from fibonacci import benchmark

benchmark(35)  # Compare all algorithms for F(35)
```

## Advanced Usage

### Matrix Exponentiation Method

The matrix method uses the identity:

```
| F(n+1)  F(n)   |   | 1  1 |^n
| F(n)    F(n-1) | = | 1  0 |
```

This allows computing F(n) in O(log n) time using fast matrix exponentiation.

## License

MIT License

## Author

Chang Yuanhang (cyhang@mail.ustc.edu.cn)

University of Science and Technology of China

---

*Exploring the beauty of mathematics through code*
