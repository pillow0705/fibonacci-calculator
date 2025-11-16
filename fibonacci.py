#!/usr/bin/env python3
"""
Fibonacci Calculator
Multiple implementations with performance comparison
Author: Chang Yuanhang (cyhang@mail.ustc.edu.cn)
"""

import time
from functools import lru_cache
from typing import List, Generator


class FibonacciCalculator:
    """Fibonacci sequence calculator with multiple algorithms"""

    @staticmethod
    def recursive(n: int) -> int:
        """
        Recursive implementation (slow for large n)
        Time complexity: O(2^n)
        """
        if n <= 1:
            return n
        return FibonacciCalculator.recursive(n - 1) + FibonacciCalculator.recursive(n - 2)

    @staticmethod
    @lru_cache(maxsize=None)
    def memoized(n: int) -> int:
        """
        Memoized recursive implementation
        Time complexity: O(n)
        """
        if n <= 1:
            return n
        return FibonacciCalculator.memoized(n - 1) + FibonacciCalculator.memoized(n - 2)

    @staticmethod
    def iterative(n: int) -> int:
        """
        Iterative implementation
        Time complexity: O(n)
        Space complexity: O(1)
        """
        if n <= 1:
            return n

        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

    @staticmethod
    def matrix(n: int) -> int:
        """
        Matrix exponentiation method
        Time complexity: O(log n)
        """
        def matrix_mult(A, B):
            return [
                [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
                [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]
            ]

        def matrix_pow(M, n):
            if n == 1:
                return M
            if n % 2 == 0:
                half = matrix_pow(M, n // 2)
                return matrix_mult(half, half)
            else:
                return matrix_mult(M, matrix_pow(M, n - 1))

        if n <= 1:
            return n

        F = [[1, 1], [1, 0]]
        result = matrix_pow(F, n)
        return result[0][1]

    @staticmethod
    def generator(n: int) -> Generator[int, None, None]:
        """
        Generator that yields Fibonacci numbers up to n-th term
        """
        a, b = 0, 1
        for _ in range(n + 1):
            yield a
            a, b = b, a + b

    @staticmethod
    def sequence(n: int) -> List[int]:
        """
        Generate Fibonacci sequence up to n-th term
        """
        return list(FibonacciCalculator.generator(n))


def benchmark(n: int = 30):
    """Benchmark different implementations"""
    methods = [
        ("Iterative", FibonacciCalculator.iterative),
        ("Memoized", FibonacciCalculator.memoized),
        ("Matrix", FibonacciCalculator.matrix),
    ]

    # Add recursive only for small n (it's too slow)
    if n <= 35:
        methods.insert(0, ("Recursive", FibonacciCalculator.recursive))

    print(f"Computing Fibonacci({n}):\n")

    for name, method in methods:
        start = time.perf_counter()
        result = method(n)
        elapsed = time.perf_counter() - start
        print(f"{name:12} -> {result:20d} ({elapsed:.6f}s)")


def main():
    """Interactive CLI"""
    print("=" * 50)
    print("Fibonacci Calculator")
    print("=" * 50)

    while True:
        print("\nOptions:")
        print("1. Calculate Fibonacci(n)")
        print("2. Show sequence up to n")
        print("3. Benchmark algorithms")
        print("4. Exit")

        choice = input("\nSelect (1-4): ").strip()

        if choice == "1":
            try:
                n = int(input("Enter n: "))
                result = FibonacciCalculator.iterative(n)
                print(f"\nFibonacci({n}) = {result}")
            except ValueError:
                print("Invalid input!")

        elif choice == "2":
            try:
                n = int(input("Enter n: "))
                if n > 100:
                    print("n is too large, showing first 100 terms")
                    n = 100
                sequence = FibonacciCalculator.sequence(n)
                print(f"\nFibonacci sequence (0 to {n}):")
                for i, fib in enumerate(sequence):
                    print(f"F({i}) = {fib}")
            except ValueError:
                print("Invalid input!")

        elif choice == "3":
            try:
                n = int(input("Enter n (recommended <= 40): "))
                benchmark(n)
            except ValueError:
                print("Invalid input!")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    # Quick test
    print("Quick test:")
    print(f"First 10 Fibonacci numbers: {FibonacciCalculator.sequence(10)}")
    print()

    # Run interactive mode
    main()
