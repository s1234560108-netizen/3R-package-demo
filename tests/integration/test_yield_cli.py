"""Integration tests for the yield calculator CLI."""

import pytest
from click.testing import CliRunner

from three_r_package.scripts.three_r_package_script import three_r_package_cli


@pytest.mark.parametrize(
    "passed, total, expected",
    [
        ("965", "1000", "97.50%"),
        ("80", "100", "80.00%"),
        ("1", "3", "33.33%"),
    ],
)
def test_yield_cli(passed, total, expected):
    """Check the complete CLI calculation workflow."""
    result = CliRunner().invoke(
        three_r_package_cli,
        ["--passed", passed, "--total", total],
    )
    assert result.exit_code == 0
    assert f"Yield rate: {expected}" in result.output


@pytest.mark.parametrize(
    "args, expected",
    [
        (
            ["--passed", "110", "--total", "100"],
            "Passed must be between zero and total.",
        ),
        (
            ["--passed", "0", "--total", "0"],
            "Total must be greater than zero.",
        ),
        (
            ["--passed", "1.5", "--total", "10"],
            "Invalid value",
        ),
        (
            ["--passed", "5"],
            "Both --passed and --total are required.",
        ),
        (
            ["--message", "Hello", "--passed", "5", "--total", "10"],
            "Use either --message or the yield options.",
        ),
    ],
)
def test_invalid_yield_cli(args, expected):
    """Check error handling across the CLI."""
    result = CliRunner().invoke(three_r_package_cli, args)
    assert result.exit_code != 0
    assert expected in result.output
