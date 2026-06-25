"""Tests for math_utils module."""

import pytest

from repo_g4ke2eel.math_utils import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
    safe_divide,
    standard_deviation,
)


# --- factorial ---

class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="not defined for negative"):
            factorial(-1)

    def test_type_error(self):
        with pytest.raises(TypeError, match="Expected int"):
            factorial(3.5)


# --- fibonacci ---

class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_five(self):
        assert fibonacci(5) == [0, 1, 1, 2, 3]

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="must be non-negative"):
            fibonacci(-1)

    def test_type_error(self):
        with pytest.raises(TypeError):
            fibonacci(2.5)


# --- is_prime ---

class TestIsPrime:
    def test_small_primes(self):
        assert is_prime(2)
        assert is_prime(3)
        assert is_prime(5)
        assert is_prime(7)

    def test_non_primes(self):
        assert not is_prime(0)
        assert not is_prime(1)
        assert not is_prime(4)
        assert not is_prime(9)

    def test_large_prime(self):
        assert is_prime(97)

    def test_even_non_prime(self):
        assert not is_prime(6)

    def test_divisible_by_three(self):
        assert not is_prime(9)

    def test_composite_large(self):
        assert not is_prime(25)
        assert not is_prime(49)

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_prime(3.0)


# --- gcd ---

class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_zero(self):
        assert gcd(5, 0) == 5
        assert gcd(0, 5) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4

    def test_type_error(self):
        with pytest.raises(TypeError):
            gcd(1.5, 2)


# --- lcm ---

class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_zero(self):
        assert lcm(0, 5) == 0
        assert lcm(5, 0) == 0

    def test_same(self):
        assert lcm(7, 7) == 7

    def test_type_error(self):
        with pytest.raises(TypeError):
            lcm(1.5, 2)


# --- mean ---

class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3]) == 2.0

    def test_single(self):
        assert mean([5]) == 5.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty list"):
            mean([])


# --- median ---

class TestMedian:
    def test_odd(self):
        assert median([3, 1, 2]) == 2

    def test_even(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([5]) == 5

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty list"):
            median([])


# --- standard_deviation ---

class TestStandardDeviation:
    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.0) < 0.01

    def test_all_same(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty list"):
            standard_deviation([])


# --- clamp ---

class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_boundary(self):
        assert clamp(0, 0, 10) == 0
        assert clamp(10, 0, 10) == 10

    def test_invalid_range_raises(self):
        with pytest.raises(ValueError, match="min_val must be"):
            clamp(5, 10, 0)


# --- safe_divide ---

class TestSafeDivide:
    def test_normal(self):
        assert safe_divide(10, 2) == 5.0

    def test_zero_with_default(self):
        assert safe_divide(10, 0, default=0.0) == 0.0

    def test_zero_without_default_raises(self):
        with pytest.raises(ZeroDivisionError):
            safe_divide(10, 0)
