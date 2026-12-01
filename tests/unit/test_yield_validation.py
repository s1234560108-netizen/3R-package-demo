"""Tests for integer validation of product counts."""

import pytest

from three_r_package.demo_module import calculate_yield


@pytest.mark.parametrize(
    "passed, total",
    [
        (1.5, 10),
        (5, 10.5),
    ],
)
def test_calculate_yield_requires_integers(passed, total):
    """Reject non-integer product counts."""
    with pytest.raises(ValueError, match="integers"):
        calculate_yield(passed, total)
