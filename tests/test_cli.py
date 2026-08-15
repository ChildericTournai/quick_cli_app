# Copyright (c) 2026

"""Tests for the sample-cli command-line interface."""

import tempfile
import unittest
from pathlib import Path

from click.testing import CliRunner

from sample_cli import main


class SampleCliTestCase(unittest.TestCase):
    """Test cases for the sample-cli command."""

    def setUp(self) -> None:
        self.runner = CliRunner()
        self.input_dir = tempfile.TemporaryDirectory()
        self.input_file = Path(self.input_dir.name) / "input.txt"
        self.input_file.write_text("hello\nworld\n")

    def tearDown(self) -> None:
        self.input_dir.cleanup()

    def test_uppercase_stdout(self) -> None:
        """Upper-cased contents should be written to stdout."""
        result = self.runner.invoke(main, ["-i", str(self.input_file)])
        assert result.exit_code == 0
        assert result.stdout.startswith("HELLO\nWORLD\n")

    def test_output_to_file(self) -> None:
        """Upper-cased contents should be written to the output file."""
        with tempfile.NamedTemporaryFile("r", suffix=".txt") as out:
            result = self.runner.invoke(
                main, ["-i", str(self.input_file), "-o", out.name],
            )
            assert result.exit_code == 0
            assert out.read() == "HELLO\nWORLD\n"

    def test_verbose(self) -> None:
        """Verbose mode should report reading and writing to stderr."""
        result = self.runner.invoke(
            main, ["-i", str(self.input_file), "-v"],
        )
        assert result.exit_code == 0
        assert "Reading from" in result.stderr
        assert "Wrote to" in result.stderr

    def test_input_required(self) -> None:
        """The input option should be required."""
        result = self.runner.invoke(main, [])
        assert result.exit_code != 0
        assert "Missing option" in result.output

    def test_default_port(self) -> None:
        """The default port should report that the port is not set."""
        result = self.runner.invoke(main, ["-i", str(self.input_file)])
        assert result.exit_code == 0
        assert "port not set" in result.output

    def test_custom_port(self) -> None:
        """A custom port should not report that the port is not set."""
        result = self.runner.invoke(
            main, ["-i", str(self.input_file), "-p", "3000"],
        )
        assert result.exit_code == 0
        assert "port not set" not in result.output

    def test_url_set(self) -> None:
        """A provided URL should be echoed in the output."""
        result = self.runner.invoke(
            main, ["-i", str(self.input_file), "-u", "http://example.com"],
        )
        assert result.exit_code == 0
        assert "url is: http://example.com" in result.output

    def test_no_url(self) -> None:
        """The URL should not appear in the output when omitted."""
        result = self.runner.invoke(main, ["-i", str(self.input_file)])
        assert result.exit_code == 0
        assert "url is" not in result.output


if __name__ == "__main__":
    unittest.main()
