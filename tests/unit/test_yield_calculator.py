"""Unit tests for the yield calculator."""

import pytest

from three_r_package.demo_module import calculate_yield


@pytest.mark.parametrize(
    "passed, total, expected",
    [
        (965, 1000, 96.5),
        (80, 100, 80.0),
        (0, 100, 0.0),
        (100, 100, 100.0),
        (1, 3, 100 / 3),
    ],
)
def test_calculate_yield(passed, total, expected):
    """Check yield calculations for different inputs."""
    assert calculate_yield(passed, total) == pytest.approx(expected)


@pytest.mark.parametrize(
    "passed, total",
    [(110, 100), (0, 0), (-1, 100), (10, -100)],
)
def test_invalid_input(passed, total):
    """Check that invalid product counts are rejected."""
    with pytest.raises(ValueError):
        calculate_yield(passed, total)
