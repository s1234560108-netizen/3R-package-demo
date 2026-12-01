"""Unit tests for CLI dispatch logic."""

from unittest.mock import Mock

from three_r_package.scripts import three_r_package_script as cli


def test_yield_dispatch(monkeypatch):
    """Check that CLI dispatches counts to the calculator."""
    calculator = Mock(return_value=80.0)
    output = Mock()

    monkeypatch.setattr(cli, "calculate_yield", calculator)
    monkeypatch.setattr(cli.click, "echo", output)

    cli.three_r_package_cli.callback(None, 80, 100)

    calculator.assert_called_once_with(80, 100)
    output.assert_called_once_with("Yield rate: 80.00%")


def test_message_dispatch(monkeypatch):
    """Check that the original message feature is dispatched."""
    hello = Mock(return_value="Hello world!: Hello")
    output = Mock()

    monkeypatch.setattr(cli, "hello_world", hello)
    monkeypatch.setattr(cli.click, "echo", output)

    cli.three_r_package_cli.callback("Hello", None, None)

    hello.assert_called_once_with("Hello")
    output.assert_called_once_with("Hello world!: Hello")
