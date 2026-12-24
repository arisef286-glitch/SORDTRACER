import contextlib
import io
import unittest
from unittest import mock

import phonenumbers

from main import FIELDS, analyze_number, main


class AnalyzeNumberTests(unittest.TestCase):
    def test_valid_indian_mobile(self):
        info = analyze_number("+919876543210")
        self.assertEqual(info["Valid"], "True")
        self.assertEqual(info["Possible"], "True")
        self.assertEqual(info["Region"], "India")
        self.assertEqual(info["Carrier"], "Airtel")
        self.assertEqual(info["Country Code"], "+91")
        self.assertEqual(info["National Number"], "9876543210")
        self.assertEqual(info["Timezones"], "Asia/Calcutta")

    def test_valid_us_number(self):
        info = analyze_number("+14155552671")
        self.assertEqual(info["Valid"], "True")
        self.assertEqual(info["Region"], "San Francisco, CA")
        self.assertEqual(info["Country Code"], "+1")
        self.assertEqual(info["Timezones"], "America/Los_Angeles")

    def test_valid_uk_number(self):
        info = analyze_number("+442079460958")
        self.assertEqual(info["Valid"], "True")
        self.assertEqual(info["Region"], "London")
        self.assertEqual(info["Timezones"], "Europe/London")

    def test_whitespace_is_stripped(self):
        info = analyze_number("  +919876543210  ")
        self.assertEqual(info["Valid"], "True")

    def test_invalid_but_possible_number(self):
        info = analyze_number("+9199876543210")
        self.assertEqual(info["Valid"], "False")
        self.assertEqual(info["Possible"], "True")

    def test_all_fields_are_present(self):
        info = analyze_number("+919876543210")
        self.assertEqual(tuple(info.keys()), FIELDS)
        self.assertTrue(all(isinstance(value, str) and value for value in info.values()))

    def test_unparseable_number_raises(self):
        with self.assertRaises(phonenumbers.NumberParseException):
            analyze_number("not-a-phone-number")

    def test_empty_string_raises(self):
        with self.assertRaises(phonenumbers.NumberParseException):
            analyze_number("")


class CommandLineTests(unittest.TestCase):
    def test_cli_prints_metadata(self):
        buffer = io.StringIO()
        with mock.patch("builtins.input", return_value="+919876543210"):
            with contextlib.redirect_stdout(buffer):
                exit_code = main()

        self.assertEqual(exit_code, 0)
        output = buffer.getvalue()
        self.assertIn("Valid: True", output)
        self.assertIn("Region: India", output)
        self.assertIn("Country Code: +91", output)

    def test_cli_reports_parse_errors(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        with mock.patch("builtins.input", return_value="garbage"):
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                exit_code = main()

        self.assertEqual(exit_code, 1)
        self.assertEqual(stdout.getvalue(), "")
        self.assertIn("Error:", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
