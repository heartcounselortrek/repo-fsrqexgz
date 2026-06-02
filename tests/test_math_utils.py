"""Comprehensive tests for math_utils module."""

import math

import pytest

from src.utils.math_utils import (
    clamp,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
    mode,
    standard_deviation,
)


class TestMean:
    def test_single_value(self):
        assert mean([5]) == 5.0

    def test_integers(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_negative_numbers(self):
        assert mean([-1, 1]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty list"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([3, 1, 2]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([7]) == 7

    def test_already_sorted(self):
        assert median([1, 2, 3]) == 2

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty list"):
            median([])


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == 2

    def test_no_mode(self):
        assert mode([1, 2, 3]) is None

    def test_repeated_elements(self):
        # All elements are the same → all have the same count → no unique mode
        assert mode([5, 5, 5]) is None

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty list"):
            mode([])


class TestStandardDeviation:
    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.138) < 0.01

    def test_identical_values(self):
        assert standard_deviation([5, 5]) == 0.0

    def test_too_few_raises(self):
        with pytest.raises(ValueError, match="at least 2"):
            standard_deviation([1])

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="at least 2"):
            standard_deviation([])


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(5, 0) == 5

    def test_negative_values(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_same_number(self):
        assert lcm(5, 5) == 5

    def test_with_zero(self):
        assert lcm(0, 5) == 0

    def test_negative(self):
        assert lcm(-4, 6) == 12


class TestIsPrime:
    @pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 97])
    def test_primes(self, n):
        assert is_prime(n) is True

    @pytest.mark.parametrize("n", [0, 1, 4, 6, 9, 15, 100])
    def test_non_primes(self, n):
        assert is_prime(n) is False

    def test_negative(self):
        assert is_prime(-5) is False

    def test_large_prime(self):
        assert is_prime(7919) is True

    def test_composite_divisible_by_i_plus_2(self):
        # 25 = 5*5, caught by n % i == 0; 35 = 5*7, caught by n % (i+2) == 0
        assert is_prime(35) is False


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_two(self):
        assert fibonacci(2) == [0, 1]

    def test_ten(self):
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            fibonacci(-1)


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_min(self):
        assert clamp(0, 0, 10) == 0

    def test_at_max(self):
        assert clamp(10, 0, 10) == 10
