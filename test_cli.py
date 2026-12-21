import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-uptime-format.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_regression(self):
        for data in ('', 'not-a-counter'):
            result = subprocess.run([sys.executable, SCRIPT], input=data,
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('uptime in seconds', result.stderr)
            self.assertNotIn('Traceback', result.stderr)

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        self.check(['--ms'], '59.9999 42.0', '0d 00:00:59.999')
        self.check(['--ms', '86400.1'], '', '1d 00:00:00.100')

    def test_json_lines(self):
        args = ['--jsonl', '--ms', '90061.125']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'days': 1, 'hours': 1, 'minutes': 1, 'seconds': 1, 'milliseconds': 125}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check([], '60.80 123.45', '0d 00:01:00')
        self.check(['86400'], '', '1d 00:00:00')
        self.check(['-1'], '', None)

if __name__ == '__main__':
    unittest.main()
