"""Verify remote-policy-value-mapping through the installed command."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path


class CommandTests(unittest.TestCase):
    """Compare command results with independently specified cases."""

    def test_examples(self):
        """Check valid outputs and diagnostic failures through JSON and process status."""
        cases = [('falsy values',
          {'show_overlay': False, 'idle_seconds': 0, 'display_title': ''},
          {'settings': {'overlayEnabled': False, 'idleTimeout': 0, 'title': '', 'tone': 'neutral'},
           'explicit': {'show_overlay': 'overlayEnabled',
                        'idle_seconds': 'idleTimeout',
                        'display_title': 'title'}},
          None),
         ('omitted',
          {},
          {'settings': {'overlayEnabled': True,
                        'idleTimeout': 300,
                        'title': 'Training',
                        'tone': 'neutral'},
           'explicit': {}},
          None),
         ('bool is not int', {'idle_seconds': False}, None, 'incorrect type')]
        with tempfile.TemporaryDirectory() as work:
            scenario = Path(work) / "scenario.json"
            for name, payload, expected, diagnostic in cases:
                with self.subTest(case=name):
                    scenario.write_text(json.dumps(payload), encoding="utf-8")
                    result = subprocess.run(["remote-policy-value-mapping", scenario], capture_output=True,
                                            text=True, timeout=8)
                    if diagnostic is None:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(json.loads(result.stdout), expected)
                    else:
                        self.assertEqual(result.returncode, 2)
                        self.assertEqual(result.stdout, "")
                        self.assertIn(diagnostic, result.stderr)
